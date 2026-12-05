# Dockerfile patterns

These are starting patterns, not universal copy-and-paste defaults. Replace version placeholders with supported versions, use lockfiles, pin verified base-image digests for production, and test the final image on its target architecture.

## Go: multi-stage build with `scratch`

See the runnable [Go example](../examples/go-scratch/README.md). It includes BuildKit cache mounts, cross-platform build args, CA certificates, a numeric non-root user, and exec-form startup.

A compact pattern is:

```dockerfile
# syntax=docker/dockerfile:1
FROM golang:<supported-version>-bookworm AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download
COPY . .
RUN CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o /out/app ./cmd/app

FROM scratch AS runtime
COPY --from=build /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/
COPY --from=build /out/app /app
USER 65532:65532
ENTRYPOINT ["/app"]
```

Use `scratch` and `CGO_ENABLED=0` only after verifying there are no cgo/shared-library requirements and that every runtime asset is copied.

## Node.js: build output and production dependencies separately

```dockerfile
# syntax=docker/dockerfile:1
FROM node:<supported-major>-bookworm-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci
COPY . .
RUN npm run build

FROM node:<supported-major>-bookworm-slim AS production-deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci --omit=dev

FROM node:<supported-major>-bookworm-slim AS runtime
ENV NODE_ENV=production
WORKDIR /app
COPY --from=production-deps --chown=node:node /app/node_modules ./node_modules
COPY --from=build --chown=node:node /app/dist ./dist
COPY --from=build --chown=node:node /app/package.json ./package.json
USER node
CMD ["node", "dist/server.js"]
```

Adapt the output directory and entry point. Copy templates, migrations, runtime source, and other assets when the app needs them. Ensure native modules are built for the same compatible runtime ABI/libc as the final stage. For a static frontend, a small web-server runtime may be more appropriate than a Node runtime.

## Python: build wheels separately

```dockerfile
# syntax=docker/dockerfile:1
FROM python:<supported-version>-slim AS wheels
WORKDIR /build
COPY requirements.txt ./
RUN --mount=type=cache,target=/root/.cache/pip \
    pip wheel --wheel-dir=/wheels -r requirements.txt

FROM python:<supported-version>-slim AS runtime
WORKDIR /app
COPY requirements.txt ./
RUN --mount=type=bind,from=wheels,source=/wheels,target=/wheels \
    pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt
COPY . .
USER 10001:10001
CMD ["python", "-m", "your_package"]
```

Ensure the runtime contains shared libraries required by compiled wheels. Use a lockfile or a fully pinned requirements input when reproducibility requires it. Do not use `--no-cache-dir` and a persistent pip cache strategy inconsistently.

## Debian/Ubuntu package installation

Without BuildKit apt cache mounts:

```dockerfile
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       ca-certificates \
       libexample1 \
    && rm -rf /var/lib/apt/lists/*
```

With BuildKit cache mounts, follow the Docker apt-cache recipe and use `sharing=locked` for apt cache directories. Choose one coherent strategy; do not mechanically add cache deletion to a cache-mount recipe.

## BuildKit secret mount for private dependencies

```bash
docker buildx build \
  --secret id=private_token,src=/secure/path/token.txt \
  -t app:build .
```

```dockerfile
RUN --mount=type=secret,id=private_token \
    PRIVATE_TOKEN="$(cat /run/secrets/private_token)" \
    ./download-private-dependency.sh
```

Do not print the secret or persist it in generated files, logs, package config, caches, or image content. Use an SSH mount for private Git operations when that is the appropriate credential type.

## Exec-form startup

```dockerfile
ENTRYPOINT ["/app/server"]
```

or:

```dockerfile
CMD ["node", "dist/server.js"]
```

If a wrapper is required, make it end with `exec` so the application replaces the wrapper process. The application itself must handle `SIGTERM` and shut down gracefully.

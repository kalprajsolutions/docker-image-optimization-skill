---
name: docker-image-optimization
description: Use when creating, reviewing, debugging, or optimizing Dockerfiles and container images to reduce runtime image size and build time while preserving application behavior, dependency compatibility, secret safety, graceful shutdown, reproducibility, and security. Covers image layers, build context, .dockerignore, cache-aware dependency installation, package cleanup, multi-stage builds, minimal runtime images, BuildKit secrets and cache mounts, non-root execution, exec-form startup, digest pinning, scanning, and validation.
license: MIT
compatibility: Requires Docker with BuildKit for the secret-mount and cache-mount examples. Core Dockerfile, layer, multi-stage, USER, and exec-form guidance applies more broadly. Verify builder/frontend support and target-platform compatibility before using advanced features.
metadata:
  author: Kalpraj Solutions
  version: "1.0.0"
  source: "Docker Image BEST Practices - From 1.1GB to 8MB (YouTube)"
---

# Docker Image Optimization

## Mission

Create the smallest **correct, secure, maintainable production image** that contains everything the application needs at runtime and excludes build-only tools, unnecessary files, accidental secrets, and temporary package data. Improve repeat-build performance without sacrificing reproducibility or runtime behavior.

Optimize in this order:

1. Runtime correctness and compatibility.
2. Secret safety and security posture.
3. Final production image size and attack surface.
4. Build speed and cache reuse.
5. Reproducibility and maintainability.

Never optimize only for the fewest Dockerfile lines, layers, or bytes. Never remove a dependency, CA bundle, timezone file, extension, or operational asset without verifying it is unnecessary.

## When to activate

Use this skill when asked to:

- Reduce Docker image size, pull time, or deployment footprint.
- Speed up Docker builds or improve BuildKit cache reuse.
- Create, review, or refactor a production Dockerfile.
- Separate build-time dependencies from runtime dependencies.
- Review `.dockerignore`, image layers, package installation, secrets, users, entrypoints, or base-image updates.
- Diagnose oversized images, slow rebuilds, leaked credentials, or containers that do not stop gracefully.

This is not primarily a Docker Compose networking or orchestration skill. Apply relevant sections when those topics overlap with an image-build task.

## Source fidelity and scope

The source video demonstrates a small Go HTTP server whose initial image is 1.1 GB and whose final image is under 8 MB. That result is specific to the demonstrated Go program and its self-contained binary. Do not promise the same size for Node.js, Python, PHP, Laravel, or applications that require shared libraries or other runtime assets.

The source's final Go Dockerfile is preserved in [`references/video-final-dockerfile.md`](references/video-final-dockerfile.md), and the timestamp map is in [`references/video-transcript-map.md`](references/video-transcript-map.md). The examples elsewhere in this skill are generalized or modernized patterns, not claims that the video showed those exact files.

## Mandatory workflow

### 1. Inspect the actual application before changing the Dockerfile

Inspect all relevant files and deployment assumptions:

- Every Dockerfile, `.dockerignore`, build script, Compose file, CI build command, and deployment manifest.
- Dependency manifests and lockfiles, including `go.mod`/`go.sum`, `package.json`/lockfile, `requirements.txt`/lockfile, `pyproject.toml`/lockfile, and `composer.json`/`composer.lock` as applicable.
- The production start command, health checks, exposed ports, and signal-handling behavior.
- Generated assets, templates, migrations, certificates, timezone data, locale data, fonts, static files, plugins, and dynamically loaded components.
- Native libraries, language extensions, ABI expectations, architecture, libc implementation (glibc or musl), and runtime permissions.

Record what is needed only for building, testing, linting, debugging, and production runtime. Do not decide a file or package is unused based only on a text search; inspect framework conventions, dynamic loading, native linkage, and operational workflows.

### 2. Measure a baseline

When practical, build the current production target before editing and record the image reference, size, build duration, and smoke-test result.

```bash
docker build --pull -t app:before .
docker image inspect app:before --format '{{.Size}}'
docker image history --no-trunc app:before
```

`docker image inspect` reports bytes for the local image. Registry transfer size, compressed registry size, and unpacked local disk usage are different metrics. Compare the same metric before and after. Record build duration using the same machine/cache conditions where possible. If a baseline cannot be built or measured, say so. Never invent a reduction percentage or build-time improvement.

### 3. Understand layers, build context, and cache

**Layers:** image layers are stacked. Deleting a file in a later layer hides it from the merged filesystem, but the earlier layer's bytes remain in the image history. A later `rm` does not securely erase a secret or reclaim the earlier layer's stored data.

**Build context:** the context is the set of files sent to the builder. Keep it small with a context-root `.dockerignore` and explicit `COPY` instructions. `.dockerignore` reduces context transfer and accidental inclusion; it does not replace careful Dockerfile copies or BuildKit secret mounts.

**Build cache:** Docker evaluates instructions in order. When an instruction's cache key or relevant inputs change, that instruction and dependent later instructions may need rebuilding. Order stable, expensive steps before frequently changing source files. A cached `RUN` does not automatically notice that a remote package repository has changed.

### 4. Create a project-specific `.dockerignore`

Start with likely exclusions, then confirm each one against every build stage. Typical candidates:

```dockerignore
.git
.github
.idea
.vscode
.DS_Store
.env
.env.*
!.env.example
*.log
coverage
.nyc_output
.tmp
tmp
node_modules
```

This is not a universal file to paste unchanged. For example, keep `node_modules` out when dependencies are installed inside the image, but do not exclude it if the build intentionally consumes a prebuilt directory. Do not exclude `vendor`, `dist`, `build`, `public/build`, tests, generated files, or manifests when a stage needs them.

Never copy real `.env` files, passwords, private keys, cloud credentials, or local test tokens into an image. `.dockerignore` is defense in depth, not a secret-delivery mechanism.

### 5. Order instructions for cache reuse

Use this general pattern:

1. Base image and stable OS setup.
2. Dependency manifests and lockfiles.
3. Dependency download/install.
4. Frequently changed source code.
5. Build output and final runtime assembly.

Go:

```dockerfile
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
```

Node.js:

```dockerfile
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
```

Use the equivalent manifests for the actual ecosystem. Prefer lockfile-respecting installs such as `npm ci`, frozen/locked package-manager modes, and Composer installs based on the committed `composer.lock`. Do not run an unconstrained dependency update as part of an ordinary production image build.

Use BuildKit cache mounts when they materially speed up repeated downloads or compilation. Cache mounts improve build performance; they are not runtime contents and do not inherently reduce the final image size. See [`references/dockerfile-patterns.md`](references/dockerfile-patterns.md).

### 6. Remove unnecessary packages and clean within the same layer

Do not install editors, process viewers, database clients, compilers, headers, package managers, test tools, or debugging utilities in the final stage unless production genuinely needs them. Keep build tools in a build stage.

For Debian/Ubuntu-based images without an apt cache mount:

```dockerfile
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       ca-certificates \
       libexample1 \
    && rm -rf /var/lib/apt/lists/*
```

Keep `apt-get update`, installation, and apt-list cleanup in the same `RUN`. Otherwise Docker may reuse a cached package-index layer when the install command changes. Removing data in a later layer does not reclaim bytes stored in an earlier one.

If using BuildKit apt cache mounts, follow Docker's current recipe and use `sharing=locked` for apt's shared cache directories. Do not mechanically combine cache mounts with cache deletion. Apply equivalent, deliberate cache handling to npm, pip, Composer, Go, and other package managers.

### 7. Use multi-stage builds

Use named stages such as `deps`, `build`, `test`, and `runtime`. Keep compilers, SDKs, source archives, test tools, and development dependencies out of the final stage unless required at runtime. Copy only the artifacts and runtime assets the application needs.

Choose the final base image based on compatibility and support, not size alone. Verify CPU architecture, libc (glibc versus musl), native extensions, shared-library dependencies, CA certificates, timezone data, locale data, fonts, and dynamically loaded files.

**Use `scratch` only when the application can genuinely run without an operating-system userspace.** It contains no shell, package manager, CA bundle, timezone database, user database, or debugging utilities. Copy every required runtime asset explicitly. Static Go binaries are a common candidate, but `CGO_ENABLED=0` is not safe to apply blindly when the app or dependencies require cgo or native libraries.

For Node.js and Python, the final image normally still needs the language runtime. For PHP/Laravel, keep the PHP runtime and required extensions, production Composer dependencies, and framework assets. Multi-stage builds still remove compilers, test tools, and frontend build tooling. See [`references/php-laravel.md`](references/php-laravel.md).

Do not choose Alpine solely because its download size is smaller. Check musl/glibc compatibility, native modules, and performance. A compatible slim Debian-based runtime may be safer and more maintainable.

### 8. Handle build credentials with BuildKit secret or SSH mounts

Never pass secrets through Dockerfile `ARG`, `ENV`, or `COPY`. Supply credentials to the build and mount them only in the instruction that requires them.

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

Adapt the secret ID and consuming command. Never print the secret or write it into source files, generated artifacts, logs, package-manager configuration, caches, or image layers. Use an SSH mount for private Git access when appropriate.

A BuildKit secret mount prevents the mounted secret from being automatically committed as a layer, but the command can still leak it. Secret contents do not normally invalidate the build cache; if a changed secret must force a step to rerun, use a non-secret cache-busting value. Never use the secret itself as that value.

If a credential was ever included in a published or shared image, deleting it from a later image is not enough. Revoke or rotate it, assess access, and treat existing copies/caches as exposed.

### 9. Run as a non-root user

Use a dedicated unprivileged UID/GID in the final stage. For `scratch`, a numeric identity such as `65532:65532` works without `/etc/passwd`. For other images, use a suitable existing non-root account or create one. Ensure only required directories are writable and ownership is correct.

Do not solve permission errors by running as root or making the whole filesystem world-writable. Test the actual runtime paths, including Laravel `storage` and `bootstrap/cache` where relevant.

### 10. Start the application with exec form and handle shutdown

Use exec-form `ENTRYPOINT` or `CMD` for the main process:

```dockerfile
ENTRYPOINT ["/server"]
```

or:

```dockerfile
CMD ["node", "dist/server.js"]
```

Shell-form startup can put a shell between Docker and the application. Prefer exec form, or ensure a required wrapper script replaces itself with the application using `exec`. The application must still handle `SIGTERM` and shut down gracefully. Test container stop behavior using the real production command and an appropriate stop timeout.

### 11. Pin base images and maintain updates

For production reproducibility, pin base images to reviewed immutable digests or follow an explicitly documented equivalent policy. A version tag is useful for readability but may move over time.

Digest pinning also means the build will keep using that exact image until the digest changes. Pair pins with reviewed Dependabot, Renovate, or equivalent update automation. Schedule rebuilds and update the pinned digest deliberately so security fixes are not missed.

### 12. Scan and validate the result

Use an image scanner in CI/release workflows, for example Docker Scout or Trivy. Triage findings rather than suppressing them solely to make a report green. Scan the final production image, not only the builder stage.

After every material optimization:

- Build the actual production target and architecture.
- Start the final image with its production command.
- Exercise representative requests and existing smoke/health checks.
- Verify TLS/CA behavior, database/native extensions, file writes, migrations, queues, scheduled jobs, and static assets as applicable.
- Test non-root permissions and graceful `SIGTERM` shutdown.
- Inspect image size and layer history again.
- Compare baseline and final measurements using identical metrics.

Use [`references/review-checklist.md`](references/review-checklist.md) before declaring an image ready to ship.

## Required final report

When the agent changes or reviews a Dockerfile, report:

1. What was changed and why.
2. Before/after image size and build duration, or state clearly which measurements were unavailable.
3. Which runtime dependencies/assets were retained and how compatibility was checked.
4. Secret, non-root, startup/signal, digest/update, and scanning status.
5. Tests/builds actually run and their results.
6. Remaining risks or items that still need human validation.

Never claim an image is smaller, faster, secure, reproducible, or production-ready without the corresponding evidence.

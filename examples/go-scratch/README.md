# Go `scratch` example

A minimal Go HTTP server used to demonstrate the Docker image optimization skill. The Dockerfile uses a multi-stage build, BuildKit cache mounts, a CA certificate bundle, a numeric non-root UID/GID, and exec-form startup. The server handles `SIGTERM` and attempts graceful shutdown.

## Requirements

- Docker with BuildKit / Buildx support.
- Network access to pull the Go builder image on the first build.

## Build

Run from this directory:

```bash
docker buildx build --load -t go-scratch-demo:local .
```

The image tag in the example Dockerfile is illustrative. For production, select a supported Go builder release and pin it to a reviewed digest. Keep the digest updated through a reviewed automated update process.

## Run and test

```bash
docker run --rm -p 8080:8080 go-scratch-demo:local
```

In another terminal:

```bash
curl http://localhost:8080
```

Expected response:

```text
Hello from a small, multi-stage Docker image.
```

Test graceful shutdown:

```bash
container_id=$(docker run -d -p 8080:8080 go-scratch-demo:local)
docker stop --time 5 "$container_id"
docker logs "$container_id"
```

Measure local image size and inspect history:

```bash
docker image inspect go-scratch-demo:local --format '{{.Size}}'
docker image history --no-trunc go-scratch-demo:local
```

Do not compare this demo's size to the video's under-8-MB result without using the same architecture, builder version, compression/size metric, and build conditions. Image size depends on Go version, architecture, binary contents, certificates, and required runtime assets.

## Why `scratch` works here

The sample is built with `CGO_ENABLED=0` and uses only the Go standard library. The final stage copies the binary and CA certificate bundle. The container uses numeric UID/GID `65532:65532`, because `scratch` has no user database. The final image has no shell or package manager.

This pattern is not suitable without changes for every Go application. If the application uses cgo, shared libraries, timezone data, templates, static files, or other external runtime assets, include them or choose a compatible minimal runtime base instead.

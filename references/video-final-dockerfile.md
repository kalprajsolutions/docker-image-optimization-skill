# Video's final Dockerfile: “ready to ship” at 09:57

**Source:** [Docker Image BEST Practices - From 1.1GB to 8MB](https://www.youtube.com/watch?v=4EeDdXNdP-A), frame supplied for this project at approximately **09:57**.

The frame shows the following Dockerfile:

```dockerfile
# stage 1: build
FROM golang:1.23 AS build
WORKDIR /app
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o server .

# stage 2: ship
FROM scratch
COPY --from=build /etc/ssl/certs /etc/ssl/certs
COPY --from=build /app/server /server
USER 65532:65532
CMD ["/server"]
```

## What the example demonstrates

- A full Go builder image is used only in the `build` stage.
- `go.mod` and `go.sum` are copied and downloaded before application source, allowing the module-download step to be reused when only source changes.
- `CGO_ENABLED=0` requests a Go build without cgo for this example.
- The final stage starts from `scratch` and copies only the compiled server and the CA certificate directory.
- `USER 65532:65532` runs the process as a numeric non-root identity without requiring a user database in `scratch`.
- `CMD ["/server"]` uses exec form, so the server is the container's main process.

## Do not paste it blindly into a production project

This is a source-faithful example, not a universal modern template:

1. `golang:1.23` is preserved because that is what the frame displays. For a new build, choose a Go release supported by your project and pin a verified image digest. Automate reviewed digest updates.
2. The Dockerfile assumes the build context contains `go.mod`, `go.sum`, and a Go `main` package at the repository root (`go build .`). Adjust the build target and copy paths for the actual application.
3. `CGO_ENABLED=0` is appropriate only if the application and all dependencies can run without cgo/native shared libraries. Validate the produced binary.
4. Confirm that the builder contains the required CA certificates. Copy any other runtime data the application needs, such as timezone data, templates, or static assets.
5. `scratch` has no shell, package manager, CA bundle, timezone database, or user account database. It is unsuitable when the application needs those files or shared libraries that are not copied in.
6. A numeric non-root identity does not create writable directories. Create/copy only the necessary paths with correct ownership if the process must write files.
7. Exec form delivers stop signals directly to the main process, but the application still needs correct `SIGTERM` handling. Test graceful shutdown.
8. The frame does not show `.dockerignore`, CI tests, scanning, or digest pinning. Add those safeguards for a real project.

For a more adaptable Go example with BuildKit cache mounts and explicit cross-platform build arguments, see [`../examples/go-scratch/Dockerfile`](../examples/go-scratch/Dockerfile).

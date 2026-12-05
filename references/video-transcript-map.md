# Video transcript map

**Primary source:** User-supplied English auto-generated captions for [Docker Image BEST Practices - From 1.1GB to 8MB](https://www.youtube.com/watch?v=4EeDdXNdP-A). This file summarizes the source; it does not reproduce the full transcript.

## Demonstration outcome

The video starts with a small Go web server. Its compiled program is about 8 MB, while the initial Docker image is 1.1 GB. The source also identifies a local testing password file in the image, slow rebuilds, and root execution. The demonstrated final image is under 8 MB. That result depends on this small Go program being able to run as a self-contained binary with only the required certificates copied into `scratch`.

## Timestamp map

| Approx. timestamp | What the video covers | Reusable agent instruction |
|---|---|---|
| 00:00–00:48 | 1.1 GB starting image, ~8 MB Go binary, credentials, slow builds, root process | Measure size, build time, and security separately. A small binary does not imply a small image. |
| 00:48–02:06 | Image layers and build cache; deleting a file later hides it but leaves bytes in the earlier layer | Avoid copying temporary files/secrets into committed layers. Arrange expensive steps for cache reuse. |
| 02:06–03:09 | Build context and `.dockerignore`; Git history, logs, editor settings, and local env/password files | Exclude irrelevant context and secrets, while retaining every input required by the build. |
| 03:09–04:06 | Copy `go.mod` and `go.sum`, download modules, then copy source | Copy stable dependency manifests before frequently changing source. Generalize to the project's package manager. |
| 04:06–05:16 | Remove debugging packages; combine apt update, install, and cleanup | Install only necessary runtime packages. Refresh package indexes, install, and clean in one `RUN`. |
| 05:16–07:25 | Multi-stage Go build; `scratch`; copy binary and certificates; disable cgo for the simple example | Separate build and runtime stages. Use an empty runtime only after validating linkage and every runtime asset. |
| 07:25–08:14 | BuildKit secret mounts for private dependency credentials; rotate exposed credentials | Never use `ARG`, `ENV`, or copied files for build secrets. Mount a secret only for the instruction that needs it. Rotate credentials that were shipped. |
| 08:14–08:55 | Non-root execution; numeric UID `65532` in the `scratch` example | Use an unprivileged UID/GID and explicitly manage writable paths. |
| 08:55–09:57 | Shell-form versus exec-form startup; `SIGTERM`, graceful shutdown, then “ready to ship” | Make the application the main process with exec-form startup; verify it handles `SIGTERM`. |
| 09:57–10:54 | Mutable tags, digest pinning, Dependabot/Renovate, regular rebuilds, Docker Scout/Trivy | Pin immutable base references for reproducibility, automate reviewed updates, rebuild and scan regularly. |

## Important source details

- The video explains image layers as a stack: a deletion in a later layer does not erase the file bytes stored in an earlier layer.
- The `.dockerignore` file is presented as a way to prevent Git history, logs, editor settings, and local environment files from reaching the build context.
- Dependency manifests are copied before application source so dependency downloads can be reused when only source code changes.
- Debugging utilities are removed from the runtime, and apt package-index refresh, install, and cleanup happen in the same command/layer.
- The Go example uses a full builder and an empty `scratch` final stage, copying the server and CA certificates. `CGO_ENABLED=0` is discussed for a simple Go service that does not need cgo.
- The video explicitly notes that Node.js and Python still need their language runtime in the final stage, even when multi-stage builds remove build tools.
- BuildKit secret mounts are used for build-time credentials. A credential that was already shipped must be replaced because old image copies may still exist.
- The video gives `65532` as an example numeric non-root identity for `scratch`.
- It explains that shell-form startup can prevent the application from receiving `SIGTERM` directly. Exec form starts the application as the main process. The reported 11-second versus ~1-second shutdown is a demonstration-specific result, not a performance promise.
- Digest pinning makes a base-image reference immutable, but the pin must be updated to receive security fixes. The video names Dependabot, Renovate, Docker Scout, and Trivy.

## Generalized guidance versus video-specific material

The exact Dockerfile from the 09:57 frame is transcribed in [`video-final-dockerfile.md`](video-final-dockerfile.md). The other patterns in this repository are generalized examples and are not represented as verbatim content from the video. Additional clarifications are documented in `SKILL.md` and the official Docker reference links.

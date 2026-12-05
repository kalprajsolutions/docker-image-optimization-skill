# Docker image optimization review checklist

Use this checklist before approving a production Dockerfile or claiming an image is ready to ship.

## Scope and baseline

- [ ] Production Dockerfile, build target, build context, and deployment command are identified.
- [ ] Runtime language/version, architecture, libc, native libraries, and extensions are understood.
- [ ] Runtime command, ports, health checks, writable paths, and shutdown behavior are known.
- [ ] Baseline image size and build duration are measured, or inability to measure is recorded.
- [ ] Before/after comparisons use the same size metric and comparable build conditions.

## Context, layers, and cache

- [ ] `.dockerignore` is present at the build-context root and tailored to actual build inputs.
- [ ] Local `.env` files, keys, tokens, logs, Git history, and irrelevant local outputs are excluded.
- [ ] No required source, lockfile, generated asset, test input, or runtime file is accidentally excluded.
- [ ] Large/temporary files are not copied into a committed layer and deleted only in a later layer.
- [ ] Stable dependency manifests are copied before frequently changing source.
- [ ] Lockfile-based dependency installation is used where available.
- [ ] Cache mounts are used only where helpful and do not become runtime contents.
- [ ] Remote package changes are not assumed to invalidate a cached `RUN` automatically.
- [ ] apt update/install/cleanup is combined coherently; apt cache mount recipes use appropriate locking.

## Runtime contents and base image

- [ ] Multi-stage builds keep compilers, SDKs, and build-only tools out of the final image.
- [ ] Final base is selected for compatibility, support, and security, not size alone.
- [ ] glibc/musl and native library compatibility are verified.
- [ ] Certificates, timezone data, locale data, fonts, templates, static assets, extensions, and other runtime assets are present when needed.
- [ ] `scratch` is used only when the application can run with all required runtime files explicitly copied.
- [ ] `CGO_ENABLED=0` is used only after validating that cgo/native dependencies are unnecessary.
- [ ] No compiler, SDK, test runner, package manager, or debugging tool remains unless genuinely required at runtime.

## Secrets and permissions

- [ ] Build credentials are provided with BuildKit secret or SSH mounts, not Dockerfile `ARG`, `ENV`, or `COPY`.
- [ ] Build commands do not print secrets or persist them in generated files, logs, caches, or artifacts.
- [ ] Any credential previously shipped in an image has been revoked/rotated and handled as an exposure.
- [ ] Final process runs as an appropriate non-root UID/GID.
- [ ] Only required writable paths are writable, with correct ownership and permissions.

## Startup, reproducibility, and maintenance

- [ ] Main process uses exec-form `ENTRYPOINT`/`CMD`, or a wrapper uses `exec`.
- [ ] Application handles `SIGTERM`; graceful shutdown is tested with the configured stop timeout.
- [ ] Base image is pinned to a verified digest or another explicit immutable/versioning policy is documented.
- [ ] Digest updates are automated/reviewed through Dependabot, Renovate, or an equivalent process.
- [ ] Regular rebuilds and final-image scans are part of the maintenance/CI process.
- [ ] Scanner findings are triaged rather than silently suppressed.

## Release validation and reporting

- [ ] Final production target builds successfully for the target architecture.
- [ ] The container starts using the actual production command.
- [ ] Representative requests, smoke tests, and health checks pass.
- [ ] TLS/CA behavior, filesystem writes, queues, scheduled jobs, database drivers, and assets are tested as applicable.
- [ ] Final size and build-time measurements are recorded.
- [ ] Image history/layers are reviewed after optimization.
- [ ] Report distinguishes video-specific results from measurements of this application.
- [ ] Remaining risks and untested behavior are disclosed.

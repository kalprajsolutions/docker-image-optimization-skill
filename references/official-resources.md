# Official technical resources

The video/transcript is the primary source for the sequence of techniques captured in this skill. The following official resources are additional technical references used to clarify current Docker behavior and implementation details.

## Docker documentation

- [Building best practices](https://docs.docker.com/build/building/best-practices/), including apt update/install behavior and package installation guidance.
- [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/), for keeping build dependencies out of the final image.
- [Optimize cache usage in builds](https://docs.docker.com/build/cache/optimize/), for cache-friendly instruction ordering, build context, and mounts.
- [Build cache invalidation](https://docs.docker.com/build/cache/invalidation/), for cache keys and downstream invalidation behavior.
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), for instruction syntax and `RUN --mount` support.
- [Build secrets](https://docs.docker.com/build/building/secrets/), for secret and SSH mounts.
- [Docker Scout](https://docs.docker.com/scout/), for image analysis and supply-chain visibility.

## Agent Skills format

- [Agent Skills documentation and specification](https://agentskills.io/), for the portable `SKILL.md` folder format and frontmatter conventions.

## Video source

- [Docker Image BEST Practices - From 1.1GB to 8MB](https://www.youtube.com/watch?v=4EeDdXNdP-A), the source video for the tutorial sequence summarized in this repository.

External documentation can change. Agents should check the current official docs before relying on version-sensitive behavior or builder-specific flags.

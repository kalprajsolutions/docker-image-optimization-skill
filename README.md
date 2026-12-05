# Docker Image Optimization Skill

[![Validate repository](https://github.com/kalprajsolutions/docker-image-optimization-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/kalprajsolutions/docker-image-optimization-skill/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-blue.svg)](https://agentskills.io/)

A free, open-source **AI agent skill for Docker image size optimization, faster Docker builds, Dockerfile best practices, and secure production containers**. It teaches coding agents how to inspect, optimize, and validate Docker images without breaking runtime behavior or shipping secrets.

> Built by **Kalpraj Solutions**. Free to use under the MIT License.

> **Demo:**
> [![Demo](docs/demo.gif)](https://github.com/kalprajsolutions/docker-image-optimization-skill/tree/main/work/render.html)

## Install

### Quick install (recommended)

```bash
npx skills add kalprajsolutions/docker-image-optimization-skill
```

### Quick install (global)

```bash
npx skills add kalprajsolutions/docker-image-optimization-skill -g
```

### Quick install (specific agent)

```bash
npx skills add kalprajsolutions/docker-image-optimization-skill --agent claude-code
```

### Manual install

Add this repository as a skill in your agent's skills directory:

```bash
git clone https://github.com/kalprajsolutions/docker-image-optimization-skill.git ~/.agent-skills/docker-image-optimization
```

Then point your agent at the skill directory. The entry point is `SKILL.md`.

> **Live demo:** <!-- TODO: add a Codespaces link (https://codespaces.new/kalprajsolutions/docker-image-optimization-skill) or a hosted playground URL -->
> Try it in a browser: [Open in Codespaces](https://codespaces.new/kalprajsolutions/docker-image-optimization-skill)

## What this skill helps agents do

- Reduce Docker image size by separating build tools from runtime dependencies with multi-stage builds.
- Improve Docker build speed through cache-aware Dockerfile ordering and BuildKit cache mounts.
- Keep build contexts small and exclude local files and secrets with a project-specific `.dockerignore`.
- Understand why deleting a file in a later image layer does not remove the earlier layer's bytes.
- Install only required runtime packages and clean package metadata in the same layer.
- Select safe minimal runtime images, including `scratch` where the application is genuinely self-contained.
- Use BuildKit secret and SSH mounts instead of baking credentials into image history or layers.
- Run containers as non-root and use exec-form startup for proper signal delivery.
- Pin base-image digests, automate reviewed updates, scan images, and measure results.
- Apply the same principles to Go, Node.js, Python, PHP, and Laravel projects.

## Why this repository exists

The skill is based primarily on the video **“Docker Image BEST Practices - From 1.1GB to 8MB”** and the English auto-generated transcript supplied for this project. The video follows a small Go web server from an initial 1.1 GB image to a final image under 8 MB, while also addressing build caching, local credential exposure, root execution, and graceful shutdown.

The under-8-MB outcome is specific to that Go example. Node.js, Python, PHP, and other applications still need their language runtime and any native/runtime assets they depend on. This repository teaches the method, not an unrealistic universal size target.

See the [video transcript map](references/video-transcript-map.md) and the [exact final Dockerfile shown at 09:57](references/video-final-dockerfile.md).

## Quick start

### For an AI agent

Give your agent access to this repository as an Agent Skills-compatible skill. The required entry point is the root [`SKILL.md`](SKILL.md). Keep the `references/` folder alongside it so the agent can load the language patterns and checklists when needed.

The repository follows the open [Agent Skills format](https://agentskills.io/): a skill directory contains a `SKILL.md` file with YAML frontmatter and may include supporting references, examples, and scripts. Install it in the skills location supported by your agent or coding environment. Tool-specific discovery paths differ, so use that product's current skill-installation documentation.

### For a developer

Read [`SKILL.md`](SKILL.md), then try the runnable [Go multi-stage `scratch` example](examples/go-scratch/README.md). It uses a build stage, cache mounts, a non-root numeric UID, CA certificates, and exec-form startup.

## Repository contents

```text
.
├── SKILL.md                         # Agent Skills entry point
├── README.md                        # Project overview and quick start
├── LICENSE                          # MIT license
├── CONTRIBUTING.md                  # Contribution workflow
├── CODE_OF_CONDUCT.md               # Community expectations
├── SECURITY.md                      # Vulnerability reporting
├── SUPPORT.md                       # Help and support channels
├── PUBLISHING.md                    # GitHub repository setup instructions
├── THIRD_PARTY_NOTICES.md           # Source attribution and scope of license
├── CITATION.cff                     # Citation metadata
├── CHANGELOG.md                     # Release history
├── references/
│   ├── video-transcript-map.md      # Topic map with timestamps
│   ├── video-final-dockerfile.md    # Dockerfile transcribed from the 09:57 frame
│   ├── dockerfile-patterns.md      # Go, Node.js, Python, BuildKit patterns
│   ├── php-laravel.md               # PHP and Laravel-specific notes
│   ├── review-checklist.md          # Production review checklist
│   └── official-resources.md        # Official technical references
├── examples/go-scratch/             # Runnable sample Go HTTP service
├── scripts/validate_repo.py         # Dependency-free repository checks
└── .github/                          # CI workflow and contribution templates
```

## Main optimization workflow

1. Inspect the real application, Dockerfile, dependency locks, runtime assets, and deployment requirements.
2. Measure the baseline image size and build duration.
3. Reduce the build context with a carefully reviewed `.dockerignore`.
4. Order stable dependency steps before frequently changing source files.
5. Remove unused packages and clean caches within the same layer.
6. Build in dedicated stages and copy only runtime artifacts into the final stage.
7. Use `scratch` only when the application is compatible with an empty userspace.
8. Mount build secrets safely, run as non-root, and use exec-form startup.
9. Pin base-image digests and automate reviewed updates.
10. Scan, test, and measure the final image before reporting results.

## Suggested GitHub repository metadata

The recommended repository name and discoverability settings are documented in [`PUBLISHING.md`](PUBLISHING.md). Use the project name exactly as shown below:

**Repository:** `kalprajsolutions/docker-image-optimization-skill`

**Description:** Portable AI agent skill for Docker image size optimization, faster Docker builds, Dockerfile best practices, and secure production containers.

Suggested topics: `docker`, `dockerfile`, `docker-image`, `docker-image-optimization`, `docker-image-size`, `multi-stage-build`, `buildkit`, `containerization`, `devops`, `docker-security`, `docker-best-practices`, `agent-skills`, `ai-agents`.

## Technical references

The skill is grounded in the supplied video/transcript and cross-checked against Docker's official documentation. The source list is maintained in [official resources](references/official-resources.md).

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), follow the [Code of Conduct](CODE_OF_CONDUCT.md), and run:

```bash
python scripts/validate_repo.py
```

before opening a pull request.

## License

Original skill instructions, examples, and supporting documentation in this repository are released under the [MIT License](LICENSE). Third-party references remain subject to their respective owners' terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

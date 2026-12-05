# Publish this repository on GitHub

This file provides the recommended public repository settings and upload steps.

## Recommended repository name

**`docker-image-optimization-skill`**

Recommended URL:

`https://github.com/kalprajsolutions/docker-image-optimization-skill`

Why this name: it puts the primary topic phrase, **Docker image optimization**, first and clearly identifies the repository as a reusable skill. It is descriptive without narrowing the project to only image size; the skill also covers build speed, Dockerfile best practices, BuildKit, runtime security, and reproducibility.

Exact-name web search did not show an obvious competing repository at the time this package was prepared. Confirm name availability during GitHub repository creation; availability can change.

## GitHub “About” description

Use this description:

> Portable AI agent skill for Docker image size optimization, faster Docker builds, Dockerfile best practices, and secure production containers.

## Suggested GitHub topics

Add relevant topics under **About → Topics**:

- `docker`
- `dockerfile`
- `docker-image`
- `docker-image-optimization`
- `docker-image-size`
- `multi-stage-build`
- `buildkit`
- `containerization`
- `devops`
- `docker-security`
- `docker-best-practices`
- `agent-skills`
- `ai-agents`

These topics describe the actual content. Do not add unrelated trending tags or repeat the repository name as a topic.

## Repository settings

- Visibility: **Public**
- License: **MIT** (the `LICENSE` file is included)
- Description: use the sentence above
- Topics: use the relevant list above
- Default branch: `main`
- Issues: enabled
- Discussions: optional
- Private vulnerability reporting: enable if available
- Actions: allow the included validation workflow to run

## Upload with Git

1. Create an empty public repository named `docker-image-optimization-skill` under `kalprajsolutions`. Do not initialize it with a README, license, or `.gitignore`, because those files are already included here.
2. Extract this ZIP so that `README.md`, `SKILL.md`, `LICENSE`, `.github/`, and the other files are at the repository root.
3. Open a terminal in the extracted folder and run:

```bash
git init
git add .
git commit -m "Initial release: Docker image optimization skill"
git branch -M main
git remote add origin https://github.com/kalprajsolutions/docker-image-optimization-skill.git
git push -u origin main
```

4. Open the repository's **About** settings and add the description and topics above.
5. Confirm the Actions workflow passes and the README renders correctly.

If the repository already contains files, clone it first and copy these repository files into the clone instead of pushing an unrelated history.

## Public release notes

- This archive is prepared as repository content, not uploaded to GitHub automatically.
- The full YouTube transcript and its video screenshot are not redistributed in this repository. The video is linked and attributed, and its technical topics are summarized in the transcript map. This avoids treating third-party media as MIT-licensed project content.
- The MIT license applies to original project materials in this repository. See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Search visibility cannot be guaranteed by a name or topic list. The recommendation uses descriptive search terms and accurate metadata rather than keyword stuffing.

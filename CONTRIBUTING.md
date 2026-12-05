# Contributing

Thank you for helping improve this free Docker image optimization skill.

## Before opening an issue

- Search existing issues and pull requests for duplicates.
- Include the language/runtime, Dockerfile excerpt, build target, builder version, and a minimal reproduction where possible.
- Remove passwords, tokens, private registry names, internal URLs, and other sensitive information from logs and examples.

## Pull request guidelines

1. Explain the practical problem and the intended improvement.
2. Keep video-derived statements distinct from generalized or newly researched recommendations.
3. Prefer current official Docker documentation for version-sensitive behavior.
4. Do not add an optimization that removes runtime files or security controls without validation guidance.
5. Keep examples reproducible and label placeholders clearly.
6. Update the checklist, transcript map, or documentation when behavior changes.
7. Run `python scripts/validate_repo.py` before submitting.

## Style

- Use clear, direct Markdown.
- Use lowercase hyphenated names for skill folders and file paths where practical.
- Keep the root `SKILL.md` focused on agent instructions. Put long examples and supporting detail in `references/`.
- Do not add third-party images or large copied transcript sections unless redistribution rights are clear and recorded in `THIRD_PARTY_NOTICES.md`.

By contributing, you agree that your contributions are submitted under the repository's MIT License unless a different license is explicitly stated for the contributed material.

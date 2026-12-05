#!/usr/bin/env python3
"""Dependency-free checks for the Docker Image Optimization Skill repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "SKILL.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    "PUBLISHING.md",
    "THIRD_PARTY_NOTICES.md",
    "CITATION.cff",
    "CHANGELOG.md",
    "references/video-transcript-map.md",
    "references/video-final-dockerfile.md",
    "references/dockerfile-patterns.md",
    "references/php-laravel.md",
    "references/review-checklist.md",
    "references/official-resources.md",
    "examples/go-scratch/Dockerfile",
    "examples/go-scratch/.dockerignore",
    "examples/go-scratch/go.mod",
    "examples/go-scratch/cmd/server/main.go",
    ".github/workflows/validate.yml",
]


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def validate_frontmatter(errors: list[str]) -> None:
    path = ROOT / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter.", errors)
        return
    end = text.find("\n---\n", 4)
    if end < 0:
        fail("SKILL.md frontmatter closing delimiter is missing.", errors)
        return
    frontmatter = text[4:end]
    values: dict[str, str] = {}
    for key in ("name", "description", "license", "compatibility"):
        match = re.search(rf"^{re.escape(key)}:\s*(.+)$", frontmatter, re.MULTILINE)
        if match:
            values[key] = match.group(1).strip().strip('"\'')
        elif key in ("name", "description"):
            fail(f"SKILL.md frontmatter is missing required field: {key}", errors)
    name = values.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        fail("SKILL.md name must be lowercase alphanumeric words separated by single hyphens.", errors)
    if len(name) > 64:
        fail("SKILL.md name exceeds the 64-character Agent Skills limit.", errors)
    description = values.get("description", "")
    if not description or len(description) > 1024:
        fail("SKILL.md description must be non-empty and no longer than 1024 characters.", errors)
    if values.get("license") != "MIT":
        fail("SKILL.md license should match the repository MIT license.", errors)


def validate_relative_markdown_links(errors: list[str]) -> None:
    markdown_files = [ROOT / "README.md", ROOT / "SKILL.md"]
    markdown_files.extend(sorted((ROOT / "references").glob("*.md")))
    markdown_files.extend(sorted((ROOT / "examples").rglob("*.md")))
    link_pattern = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
    for source in markdown_files:
        content = source.read_text(encoding="utf-8")
        for raw_target in link_pattern.findall(content):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#", "data:")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (source.parent / target_path).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"Link escapes repository: {source.relative_to(ROOT)} -> {target}", errors)
                continue
            if not resolved.exists():
                fail(f"Broken relative link: {source.relative_to(ROOT)} -> {target}", errors)


def validate_example(errors: list[str]) -> None:
    dockerfile = (ROOT / "examples/go-scratch/Dockerfile").read_text(encoding="utf-8")
    checks = {
        "multi-stage builder": r"(?m)^FROM\s+golang:.*\s+AS\s+build\s*$",
        "scratch runtime": r"(?m)^FROM\s+scratch\s+AS\s+runtime\s*$",
        "CA certificates": r"(?m)^COPY\s+--from=build\s+/etc/ssl/certs/ca-certificates\.crt\s+/etc/ssl/certs/",
        "non-root user": r"(?m)^USER\s+65532:65532\s*$",
        "exec-form entrypoint": r'(?m)^ENTRYPOINT\s+\["/server"\]\s*$',
    }
    for label, pattern in checks.items():
        if not re.search(pattern, dockerfile):
            fail(f"Go example is missing expected feature: {label}", errors)


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            fail(f"Required file missing: {relative}", errors)
    validate_frontmatter(errors)
    validate_relative_markdown_links(errors)
    validate_example(errors)

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Repository validation passed.")
    print(f"Checked {len(REQUIRED_FILES)} required files, Agent Skills frontmatter, relative Markdown links, and Go example essentials.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "anvil-agent-discipline" / "SKILL.md"
PLUGIN = ROOT / "plugin.json"
MANIFEST = ROOT / ".claude-plugin" / "manifest.json"

errors: list[str] = []


def parse_simple_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        raise ValueError("frontmatter must start at byte 0")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("frontmatter closing fence not found")
    raw = text[4:end]
    body = text[end + len("\n---\n") :]
    data: dict[str, object] = {}
    current_key: str | None = None
    block_lines: list[str] = []

    def flush_block() -> None:
        nonlocal current_key, block_lines
        if current_key is not None:
            data[current_key] = "\n".join(block_lines).strip()
            current_key = None
            block_lines = []

    for line in raw.splitlines():
        if current_key is not None:
            if line.startswith("  ") or not line.strip():
                block_lines.append(line[2:] if line.startswith("  ") else "")
                continue
            flush_block()

        if not line.strip() or line.startswith("  "):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "|":
            current_key = key
            block_lines = []
        elif value.startswith("[") and value.endswith("]"):
            data[key] = [item.strip() for item in value[1:-1].split(",") if item.strip()]
        else:
            data[key] = value
    flush_block()
    return data, body


content = SKILL.read_text(encoding="utf-8")
try:
    frontmatter, body = parse_simple_frontmatter(content)
except Exception as exc:
    errors.append(f"SKILL.md frontmatter error: {exc}")
    frontmatter = {}
    body = ""

name = frontmatter.get("name")
description = frontmatter.get("description")
if name != "anvil-agent-discipline":
    errors.append(f"unexpected skill name: {name!r}")
if not isinstance(description, str) or not description.strip():
    errors.append("description is required")
elif len(description) > 1024:
    errors.append(f"description too long: {len(description)} > 1024")
if len(str(name or "")) > 64:
    errors.append("name too long")
for key in ("version", "author", "license", "metadata"):
    if key not in frontmatter and key not in content.split("\n---\n", 1)[0]:
        errors.append(f"missing frontmatter key: {key}")
if not body.strip():
    errors.append("SKILL.md body is empty")
if len(content) > 100_000:
    errors.append(f"SKILL.md too large: {len(content)} > 100000")

for json_path in (PLUGIN, MANIFEST):
    try:
        json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON {json_path.relative_to(ROOT)}: {exc}")

text_files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
joined_by_file: list[tuple[pathlib.Path, str]] = [
    (p, p.read_text(encoding="utf-8", errors="ignore")) for p in text_files
]

secret_patterns = (
    r"gho_[A-Za-z0-9_]+",
    r"github_pat_[A-Za-z0-9_]+",
    r"sk-[A-Za-z0-9_-]{20,}",
    r"AKIA[0-9A-Z]{16}",
)
# The validator file contains the regex definitions themselves; skip it for secret-pattern matches.
for path, text in joined_by_file:
    if path.relative_to(ROOT) == pathlib.Path("scripts/validate.py"):
        continue
    for pattern in secret_patterns:
        if re.search(pattern, text):
            errors.append(f"possible secret in {path.relative_to(ROOT)} matched pattern: {pattern}")

private_path_patterns = (
    r"/home/[A-Za-z0-9._-]+",
    r"/Users/[A-Za-z0-9._-]+",
    r"/tmp/[A-Za-z0-9._-]*fable[A-Za-z0-9._/-]*",
)
for path, text in joined_by_file:
    if path.relative_to(ROOT) == pathlib.Path("scripts/validate.py"):
        continue
    for pattern in private_path_patterns:
        if re.search(pattern, text):
            errors.append(f"private/local path in {path.relative_to(ROOT)} matched pattern: {pattern}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Validation passed")
print(f"- skill: {SKILL.relative_to(ROOT)}")
print(f"- chars: {len(content)}")
print(f"- json: {PLUGIN.relative_to(ROOT)}, {MANIFEST.relative_to(ROOT)}")

#!/usr/bin/env python3
"""Check the skill and build the release zip.

    python scripts/package.py            check, then write dist/personal-shopper.zip
    python scripts/package.py --check    check only

Needs Python 3.8+ and nothing else. The zip holds one top-level folder,
personal-shopper/, which is the layout the Claude apps expect on upload.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "personal-shopper"
SKILL = ROOT / "skills" / NAME
OUT = ROOT / "dist" / f"{NAME}.zip"


def frontmatter(text):
    """Read the few YAML shapes this skill's header uses (no PyYAML needed)."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    data, key = {}, None
    for line in match.group(1).split("\n"):
        top = re.match(r"([A-Za-z-]+):\s*(.*)$", line)
        if top:
            key, value = top.group(1), top.group(2).strip()
            data[key] = "" if value in (">", "|", ">-", "|-") else value.strip("\"'")
        elif key and line.startswith("  "):
            sub = re.match(r"\s+([A-Za-z-]+):\s*(.+)$", line)
            if data[key] == "" and sub and key == "metadata":
                data[key] = {}
            if isinstance(data[key], dict) and sub:
                data[key][sub.group(1)] = sub.group(2).strip().strip("\"'")
            elif not isinstance(data[key], dict):
                data[key] = (data[key] + " " + line.strip()).strip()
    return data


def check():
    problems = []
    skill_md = SKILL / "SKILL.md"
    if not skill_md.is_file():
        return [f"missing {skill_md.relative_to(ROOT)}"], None
    text = skill_md.read_text(encoding="utf-8")
    meta = frontmatter(text)
    if meta is None:
        return ["SKILL.md has no frontmatter block"], None

    # Rules from the Agent Skills specification (agentskills.io/specification).
    name = meta.get("name", "")
    if name != NAME:
        problems.append(f"name is {name!r}; it must match the folder, {NAME!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append("name must be lowercase letters, digits and single hyphens, 64 chars at most")
    description = meta.get("description", "")
    if not 1 <= len(description) <= 1024:
        problems.append(f"description is {len(description)} characters; the limit is 1024")
    lines = text.count("\n")
    if lines > 500:
        problems.append(f"SKILL.md is {lines} lines; keep it under 500")

    # Every references/ file the instructions point to must exist.
    for ref in sorted(set(re.findall(r"references/[\w./-]+\.md", text))):
        if not (SKILL / ref).is_file():
            problems.append(f"SKILL.md points to {ref}, which does not exist")

    # The version must be recorded in the changelog.
    version = (meta.get("metadata") or {}).get("version") if isinstance(meta.get("metadata"), dict) else None
    if not version:
        problems.append("metadata.version is missing from SKILL.md")
    elif f"## v{version} " not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        problems.append(f"CHANGELOG.md has no '## v{version}' entry")

    # The plugin manifest must name the same skill and carry no version of its
    # own: without one, Claude Code users follow this repository's commits.
    try:
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        entry = market["plugins"][0]
        if entry.get("name") != NAME:
            problems.append("marketplace.json: plugin name differs from the skill name")
        if "version" in entry:
            problems.append("marketplace.json: remove 'version' from the plugin entry (see CONTRIBUTING.md)")
    except (OSError, ValueError, KeyError, IndexError) as error:
        problems.append(f"marketplace.json: {error}")
    return problems, version


def build():
    OUT.parent.mkdir(exist_ok=True)
    files = sorted(p for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            # A fixed timestamp makes the zip identical for identical content.
            info = zipfile.ZipInfo(f"{NAME}/{path.relative_to(SKILL).as_posix()}", (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return files


def main():
    problems, version = check()
    if problems:
        print("Problems found:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"Checks passed: {NAME} v{version}")
    if "--check" not in sys.argv[1:]:
        files = build()
        print(f"Wrote {OUT.relative_to(ROOT).as_posix()} ({len(files)} files, {OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check the frontmatter of every skills/*/SKILL.md. Standard library only.

Usage: python3 validate_skills.py [skills_dir]

Each file must open with a frontmatter block that has a name matching its folder
(lowercase letters, digits and hyphens, at most 64 characters) and a one-line
description of at most 1024 characters. Those are the limits for uploading a
skill to the Claude app.
"""
import re
import sys
from pathlib import Path


def check(folder):
    path = folder / "SKILL.md"
    if not path.is_file():
        return ["no SKILL.md"]
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not match:
        return ["no frontmatter block at the top of the file"]
    fields = dict(re.findall(r"^([a-z_-]+):[ \t]*(.*)$", match.group(1), re.M))
    errors = []
    name = fields.get("name", "")
    if name != folder.name:
        errors.append(f"name {name!r} does not match the folder name")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        errors.append("name must be 1-64 lowercase letters, digits or hyphens")
    description = fields.get("description", "")
    if not 1 <= len(description) <= 1024:
        errors.append(f"description is {len(description)} characters, need 1-1024")
    if description[:1] not in ("'", '"') and (": " in description or " #" in description):
        errors.append("unquoted description contains ': ' or ' #', which breaks YAML")
    return errors


def main():
    default = Path(__file__).resolve().parent.parent / "skills"
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    folders = sorted(p for p in root.glob("*") if p.is_dir())
    if not folders:
        print(f"no skill folders in {root}")
        return 1
    failed = 0
    for folder in folders:
        errors = check(folder)
        print(f"{'FAIL' if errors else 'ok'}  {folder.name}")
        for error in errors:
            print(f"      {error}")
        failed += bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

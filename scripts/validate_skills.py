from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


FRONTMATTER = re.compile(r"^---\n(?P<body>.*?)\n---\n", re.DOTALL)
NAME = re.compile(r"^[a-z0-9-]+$")


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter")

    data: dict[str, str] = {}
    for line in match.group("body").splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    rel = path.relative_to(ROOT)
    try:
        data = parse_frontmatter(path)
    except ValueError as exc:
        return [f"{rel}: {exc}"]

    name = data.get("name")
    description = data.get("description")

    if not name:
        errors.append(f"{rel}: missing name")
    elif not NAME.match(name):
        errors.append(f"{rel}: name must be lowercase letters, numbers, and hyphens")

    if not description:
        errors.append(f"{rel}: missing description")
    elif not description.startswith("Use when"):
        errors.append(f"{rel}: description should start with 'Use when'")

    if set(data) != {"name", "description"}:
        errors.append(f"{rel}: frontmatter should contain only name and description")

    directory_name = path.parent.name
    is_root_skill = path == ROOT / "SKILL.md"
    if name and not is_root_skill and directory_name != name:
        errors.append(f"{rel}: directory name '{directory_name}' does not match skill name '{name}'")

    text = path.read_text(encoding="utf-8")
    if "Completion Criteria" not in text:
        errors.append(f"{rel}: missing Completion Criteria section")

    if path.parts[-3] in {"frontend", "backend", "mobile", "desktop", "engineering"}:
        if "shared/conventions.md" not in text:
            errors.append(f"{rel}: should reference shared/conventions.md")

    return errors


def main() -> int:
    skill_files = []
    root_skill = ROOT / "SKILL.md"
    if root_skill.exists():
        skill_files.append(root_skill)
    skill_files.extend(sorted(SKILLS.glob("**/SKILL.md")))
    if not skill_files:
        print("No SKILL.md files found.")
        return 1

    errors: list[str] = []
    for path in skill_files:
        errors.extend(validate_skill(path))

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_files)} skill files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

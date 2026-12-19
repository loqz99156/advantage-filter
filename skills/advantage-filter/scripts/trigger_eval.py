#!/usr/bin/env python3
"""Validate trigger boundary metadata in SKILL.md and eval coverage in evals/evals.json."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_TAGS = {
    "low-evidence",
    "abstract-trait",
    "scattered-material",
    "label-training",
    "complete-plan",
    "near-neighbor",
    "commercial-handoff",
    "distillation",
    "expression-rewrite",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def resolve_paths(arg: str | None) -> tuple[Path, Path]:
    default_root = Path(__file__).resolve().parent.parent
    if not arg:
        return default_root, default_root / "evals/evals.json"
    candidate = Path(arg).resolve()
    if candidate.is_dir():
        return candidate, candidate / "evals/evals.json"
    return candidate.parent.parent, candidate


def check_frontmatter_trigger(skill_path: Path) -> None:
    text = skill_path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail("SKILL.md missing frontmatter")
    frontmatter = match.group(1)
    desc_match = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    if not desc_match:
        fail("SKILL.md missing description in frontmatter")
    desc = desc_match.group(1).strip().strip('"').strip("'")
    if "Use when" not in desc:
        fail("frontmatter description should explicitly state trigger conditions ('Use when ...')")
    if not any(marker in desc for marker in ("不用于", "不适合", "Do not use", "not for")):
        fail("frontmatter description should declare negative trigger exclusions")


def main() -> None:
    root, eval_path = resolve_paths(sys.argv[1] if len(sys.argv) > 1 else None)
    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        check_frontmatter_trigger(skill_path)

    if not eval_path.is_file():
        fail(f"eval file not found: {eval_path}")

    data = json.loads(eval_path.read_text(encoding="utf-8"))
    items = data.get("evals")
    if not isinstance(items, list):
        fail("evals must be a list")

    seen_tags: set[str] = set()
    ids: set[str] = set()
    positive_count = 0
    negative_count = 0

    for item in items:
        item_id = str(item.get("id"))
        if item_id in ids:
            fail(f"duplicate eval id: {item_id}")
        ids.add(item_id)

        should_trigger = item.get("should_trigger")
        if not isinstance(should_trigger, bool):
            fail(f"eval {item_id} missing boolean should_trigger")
        if should_trigger:
            positive_count += 1
        else:
            negative_count += 1

        prompt = item.get("prompt", "")
        expected = item.get("expected_output", "")
        if len(prompt) < 20:
            fail(f"prompt too short for eval {item_id}")
        if len(expected) < 30:
            fail(f"expected_output too short for eval {item_id}")
        tags = item.get("tags", [])
        if not isinstance(tags, list):
            fail(f"tags must be list for eval {item_id}")
        seen_tags.update(str(tag) for tag in tags)

    missing = REQUIRED_TAGS - seen_tags
    if missing:
        fail(f"missing required eval tags: {', '.join(sorted(missing))}")
    if positive_count < 6 or negative_count < 2:
        fail(
            f"insufficient trigger polarity coverage: "
            f"positive={positive_count} (need >=6), negative={negative_count} (need >=2)"
        )

    print(
        f"PASS: trigger boundary and eval metadata valid "
        f"(positive={positive_count}, negative={negative_count}, tags={len(seen_tags)})"
    )


if __name__ == "__main__":
    main()

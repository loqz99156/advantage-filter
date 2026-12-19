#!/usr/bin/env python3
"""Check progressive disclosure boundaries, reference integrity, and guardrails."""
from __future__ import annotations

import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 350
MAX_SKILL_UNITS = 4000


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def count_cjk_and_words(text: str) -> int:
    """Count each CJK character individually plus ASCII word tokens."""
    return len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z0-9_]+", text))


def main() -> None:
    default_root = Path(__file__).resolve().parent.parent
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else default_root
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        fail(f"SKILL.md not found under {root}")

    text = skill_path.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    unit_count = count_cjk_and_words(text)

    if line_count > MAX_SKILL_LINES:
        fail(f"SKILL.md has too many lines: {line_count} > {MAX_SKILL_LINES}")
    if unit_count > MAX_SKILL_UNITS:
        fail(f"SKILL.md is too large: {unit_count} CJK/word units > {MAX_SKILL_UNITS}")

    if "advantage-filter" not in text:
        fail("SKILL.md must reference upstream positioning skill advantage-filter for pre-flight gating")

    referenced = set(re.findall(r"references/[A-Za-z0-9_.-]+\.md", text))
    if not referenced:
        fail("SKILL.md must reference local files under references/")

    for relative in sorted(referenced):
        if not (root / relative).is_file():
            fail(f"SKILL.md references missing file: {relative}")

    actual_refs = {f"references/{p.name}" for p in (root / "references").glob("*.md")}
    unreferenced = actual_refs - referenced
    if unreferenced:
        fail(f"unreferenced files in references/: {', '.join(sorted(unreferenced))}")

    adapters = (root / "references/platform-adapters.md").read_text(encoding="utf-8")
    for required_platform in ("X / Twitter", "小红书", "微信公众号", "抖音 / 视频号"):
        if required_platform not in adapters:
            fail(f"platform-adapters.md missing platform coverage: {required_platform}")

    print(
        f"PASS: resource boundary checks passed "
        f"(SKILL.md: {line_count} lines, {unit_count} CJK/word units, {len(referenced)} references)"
    )


if __name__ == "__main__":
    main()

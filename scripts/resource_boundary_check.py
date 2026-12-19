#!/usr/bin/env python3
"""Check progressive disclosure boundaries, reference integrity, and formula consistency."""
from __future__ import annotations

import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 350
MAX_SKILL_UNITS = 4000
CANONICAL_FORMULA = "优势 = 稳定特质 × 可传播表达 × 明确需求 × 商业承接"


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

    if "Step 0：市场需求初筛" in text or "完整定位资产交付模板" in text:
        fail("SKILL.md should keep complete-plan steps/templates in references/complete-plan.md")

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

    for rel in ("SKILL.md", "references/method-cards.md", "references/models.md"):
        content = (root / rel).read_text(encoding="utf-8")
        if CANONICAL_FORMULA not in content:
            fail(f"{rel} missing canonical formula: {CANONICAL_FORMULA}")

    method_cards = (root / "references/method-cards.md").read_text(encoding="utf-8")
    required_phrases = [
        "个人素材商业化过滤器",
        "真实性 → 需求性 → 传播性 → 稳定性 → 商业性",
        "不能承接需求的优势",
    ]
    for phrase in required_phrases:
        if phrase not in method_cards:
            fail(f"method-cards.md missing required phrase: {phrase}")

    print(
        f"PASS: resource boundary checks passed "
        f"(SKILL.md: {line_count} lines, {unit_count} CJK/word units, {len(referenced)} references)"
    )


if __name__ == "__main__":
    main()

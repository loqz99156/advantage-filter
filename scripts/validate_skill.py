#!/usr/bin/env python3
"""Validate the advantage-filter skill package structure."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def parse_simple_yaml(raw: str) -> dict:
    """Fallback YAML mapping parser supporting quoted and multiline values."""
    data: dict[str, str] = {}
    lines = raw.splitlines()
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in line:
            idx += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value in ("|", ">", "|-", ">-"):
            block_lines: list[str] = []
            idx += 1
            while idx < len(lines) and (lines[idx].startswith((" ", "\t")) or not lines[idx].strip()):
                block_lines.append(lines[idx].strip())
                idx += 1
            sep = "\n" if value.startswith("|") else " "
            data[key] = sep.join(part for part in block_lines if part).strip()
            continue
        if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
            value = value[1:-1]
        data[key] = value
        idx += 1
    return data


def parse_frontmatter(text: str) -> dict:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail("SKILL.md missing YAML frontmatter")
    raw = match.group(1)
    if yaml:
        data = yaml.safe_load(raw)
    else:
        data = parse_simple_yaml(raw)
    if not isinstance(data, dict):
        fail("frontmatter is not a mapping")
    return data


def validate_interface_yaml(path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    if yaml:
        interface = yaml.safe_load(raw)
        if not isinstance(interface, dict):
            fail("agents/interface.yaml must be a YAML mapping")
        iface = interface.get("interface", {})
        if not isinstance(iface, dict) or not iface.get("display_name"):
            fail("agents/interface.yaml missing interface.display_name")
        if not iface.get("default_prompt"):
            fail("agents/interface.yaml missing interface.default_prompt")
    else:
        print("WARN: PyYAML not installed; using fallback validation for agents/interface.yaml")
        if not re.search(r"^\s+display_name:\s*\S+", raw, re.M):
            fail("agents/interface.yaml missing interface.display_name")
        if not re.search(r"^\s+default_prompt:\s*\S+", raw, re.M):
            fail("agents/interface.yaml missing interface.default_prompt")


def main() -> None:
    default_root = Path(__file__).resolve().parent.parent
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else default_root

    required = [
        "SKILL.md",
        "README.md",
        "LICENSE",
        "manifest.json",
        "agents/interface.yaml",
        "evals/evals.json",
        "references/complete-plan.md",
        "references/method-cards.md",
        "references/execution.md",
        "references/models.md",
        "references/master-lens.md",
        "references/distillation.md",
        "references/verification.md",
        "skills/advantage-amplifier/SKILL.md",
    ]
    for relative in required:
        if not (root / relative).is_file():
            fail(f"missing required file: {relative}")

    skill_text = (root / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(skill_text)
    if frontmatter.get("name") != "advantage-filter":
        fail("frontmatter name must be advantage-filter")
    description = frontmatter.get("description")
    if not isinstance(description, str) or not description.strip():
        fail("frontmatter description is required")
    if len(description) > 500:
        fail(f"frontmatter description too long ({len(description)} > 500 chars)")

    with (root / "evals/evals.json").open(encoding="utf-8") as handle:
        evals = json.load(handle)
    if evals.get("skill_name") != "advantage-filter":
        fail("evals skill_name mismatch")
    items = evals.get("evals")
    if not isinstance(items, list) or len(items) < 8:
        fail("evals must contain at least 8 cases")
    for item in items:
        for key in ("id", "should_trigger", "prompt", "expected_output"):
            if key not in item:
                fail(f"eval item missing {key}: {item}")
        if not isinstance(item["should_trigger"], bool):
            fail(f"eval item should_trigger must be bool: {item['id']}")

    with (root / "manifest.json").open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    for key in ("name", "version", "mode", "output_contract", "near_neighbor_exclusions", "gates"):
        if key not in manifest:
            fail(f"manifest missing {key}")

    validate_interface_yaml(root / "agents/interface.yaml")

    print("PASS: skill package structure is valid")


if __name__ == "__main__":
    main()

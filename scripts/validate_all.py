#!/usr/bin/env python3
"""Run all validation scripts for every skill under skills/."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

CHECKS = (
    "validate_skill.py",
    "resource_boundary_check.py",
    "trigger_eval.py",
)


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        print(f"FAIL: skills directory not found: {skills_dir}")
        raise SystemExit(1)

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if not skill_dirs:
        print("FAIL: no skills found under skills/")
        raise SystemExit(1)

    failed = False
    for skill_dir in skill_dirs:
        print(f"=== Validating skill: {skill_dir.name} ===", flush=True)
        for script_name in CHECKS:
            script_path = skill_dir / "scripts" / script_name
            if not script_path.is_file():
                print(f"FAIL: missing script {script_path}")
                failed = True
                continue
            result = subprocess.run([sys.executable, str(script_path)], check=False)
            if result.returncode != 0:
                failed = True

    if failed:
        print("FAIL: one or more skill checks failed")
        raise SystemExit(1)

    print(f"PASS: all {len(skill_dirs)} skills passed all validation gates")


if __name__ == "__main__":
    main()

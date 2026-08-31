#!/usr/bin/env python3
"""
check_requirements_coverage.py — compares requirements in requirements.md/validation.md against test files to identify uncovered requirements.
"""

import argparse
import re
import sys
from pathlib import Path

REQ_PATTERN = re.compile(r"\[(REQ-[\w\-]+)\]\s*(.+)")
COVERS_PATTERN = re.compile(r"covers:\s*(REQ-[\w\-]+)", re.IGNORECASE)


def parse_requirements(path: Path) -> dict[str, str]:
    reqs = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = REQ_PATTERN.search(line)
        if m:
            reqs[m.group(1)] = m.group(2).strip()
    return reqs


def find_covered_ids(tests_dir: Path) -> set[str]:
    covered = set()
    for f in tests_dir.rglob("*"):
        if f.is_file() and f.suffix in {".py", ".ts", ".js", ".tsx", ".jsx"}:
            text = f.read_text(encoding="utf-8", errors="ignore")
            covered.update(COVERS_PATTERN.findall(text))
    return covered


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--requirements", required=True, type=Path)
    parser.add_argument("--tests-dir", required=True, type=Path)
    args = parser.parse_args()

    if not args.requirements.exists() or not args.tests_dir.exists():
        print("Path does not exist")
        sys.exit(1)

    reqs = parse_requirements(args.requirements)
    covered = find_covered_ids(args.tests_dir)

    missing = {rid: desc for rid, desc in reqs.items() if rid not in covered}

    print(f"Total Requirements: {len(reqs)}")
    print(f"Covered by Tests:   {len(reqs) - len(missing)}")
    print(f"Uncovered:          {len(missing)}\n")

    if missing:
        print("Uncovered Requirements:")
        for rid, desc in missing.items():
            print(f"  - {rid}: {desc}")
    else:
        print("All requirements covered.")


if __name__ == "__main__":
    main()

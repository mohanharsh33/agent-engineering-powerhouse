#!/usr/bin/env python3
"""Deterministic CLI validator for regression-test-harness (stage 07-regression)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate artifacts for regression-test-harness (07-regression).")
    parser.add_argument("--input", type=Path, help="Optional path to stage JSON artifact.")
    args = parser.parse_args()

    if args.input is not None:
        if not args.input.exists():
            print(f"ERROR: Artifact not found: {args.input}", file=sys.stderr)
            return 1
        try:
            data = json.loads(args.input.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"ERROR: Invalid JSON in {args.input}: {exc}", file=sys.stderr)
            return 1
        if not isinstance(data, dict):
            print("ERROR: Artifact root must be a JSON object.", file=sys.stderr)
            return 1
        print(f"PASSED: {args.input} validated for regression-test-harness.")
    else:
        print("READY: pass --input <artifact.json> to validate stage 07-regression.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

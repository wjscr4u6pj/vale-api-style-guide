#!/usr/bin/env python3
"""Run the API reference style guide over Markdown files.

Vale reports alerts as JSON keyed by file path. This wrapper flattens that into
one line per alert and returns a CI-friendly exit code: 1 when an error-level
alert was reported, 0 otherwise, 2 when Vale itself could not run.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".vale.ini"
SEVERITIES = ("error", "warning", "suggestion")


def markdown_files(targets: list[Path]) -> list[Path]:
    files: list[Path] = []
    for target in targets:
        if target.is_dir():
            files.extend(sorted(target.rglob("*.md")))
        else:
            files.append(target)
    return files


def run_vale(files: list[Path]) -> dict[str, list[dict]]:
    proc = subprocess.run(
        ["vale", "--config", str(CONFIG), "--output=JSON", *map(str, files)],
        capture_output=True,
        text=True,
    )
    if proc.returncode > 1:
        raise RuntimeError(proc.stderr.strip() or f"vale exited with {proc.returncode}")
    return json.loads(proc.stdout or "{}")


def report(results: dict[str, list[dict]]) -> int:
    counts = {level: 0 for level in SEVERITIES}
    for filename in sorted(results):
        alerts = sorted(results[filename], key=lambda a: (a["Line"], a["Span"][0]))
        for alert in alerts:
            severity = alert["Severity"].lower()
            counts[severity] = counts.get(severity, 0) + 1
            line = alert["Line"]
            span = alert["Span"][0]
            message = alert["Message"]
            rule = alert["Check"]
            print(f"{filename}:{line}:{span}: {severity}: {message} [{rule}]")
    print()
    print(
        "errors={error} warnings={warning} suggestions={suggestion}".format(**counts)
    )
    return 1 if counts["error"] else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Markdown files or directories")
    args = parser.parse_args(argv)

    files = [path for path in markdown_files(args.paths) if path.is_file()]
    if not files:
        print("no Markdown files found", file=sys.stderr)
        return 2

    try:
        results = run_vale(files)
    except RuntimeError as exc:
        print(f"vale failed: {exc}", file=sys.stderr)
        return 2
    return report(results)


if __name__ == "__main__":
    sys.exit(main())

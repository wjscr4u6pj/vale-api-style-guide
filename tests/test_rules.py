"""Assert that each rule fires on the fixture that exercises it.

Vale is a build dependency, not a Python one. The suite skips when the binary
is missing so `python3 -m unittest` still works on a docs-only machine.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".vale.ini"
CLEAN_FIXTURE = Path(__file__).resolve().parent / "fixtures" / "clean.md"
DIRTY_FIXTURE = ROOT / "fixtures" / "charges.md"


def checks(markdown: Path) -> set[str]:
    proc = subprocess.run(
        ["vale", "--config", str(CONFIG), "--output=JSON", str(markdown)],
        capture_output=True,
        text=True,
    )
    if proc.returncode > 1:
        raise AssertionError(proc.stderr)
    results = json.loads(proc.stdout or "{}")
    return {alert["Check"] for alerts in results.values() for alert in alerts}


@unittest.skipUnless(shutil.which("vale"), "vale is not installed")
class RuleTest(unittest.TestCase):
    def test_charges_fixture_hits_every_rule(self) -> None:
        self.assertEqual(
            checks(DIRTY_FIXTURE),
            {
                "ApiReference.HttpMethodsUpper",
                "ApiReference.NoPlease",
                "ApiReference.Substitutions",
            },
        )

    def test_clean_fixture_is_silent(self) -> None:
        self.assertEqual(checks(CLEAN_FIXTURE), set())


if __name__ == "__main__":
    unittest.main()

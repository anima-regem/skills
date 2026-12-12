"""Run with python3 -B tests/test_check_verdict.py -v from the skill directory."""
import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_verdict as cv

EXAMPLES = ROOT / "references" / "examples"


def example(name):
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


class Verdicts(unittest.TestCase):
    def setUp(self):
        self.garbage = example("garbage-agent-benchmark.json")
        self.flawed = example("flawed-own-output.json")

    def test_examples_pass(self):
        for path in sorted(EXAMPLES.glob("*.json")):
            with self.subTest(path.name):
                self.assertEqual(cv.check(json.loads(path.read_text(encoding="utf-8"))), [])

    def test_garbage_needs_fatal_flaw(self):
        self.garbage["fatal_flaws"] = []
        self.assertIn("garbage verdict needs at least one fatal flaw with evidence", cv.check(self.garbage))

    def test_flaw_needs_evidence(self):
        self.garbage["fatal_flaws"][0]["evidence"] = "  "
        self.assertTrue(any("evidence: must not be empty" in e for e in cv.check(self.garbage)))

    def test_garbage_needs_way_forward(self):
        self.garbage["way_forward"] = ""
        self.assertIn("garbage verdict needs a way forward", cv.check(self.garbage))

    def test_sound_cannot_hide_fatal_flaws(self):
        v = copy.deepcopy(self.garbage)
        v["verdict"] = "sound"
        v["message"] = "This report is sound."
        self.assertTrue(any("cannot list fatal flaws" in e for e in cv.check(v)))

    def test_flawed_needs_fix(self):
        self.flawed["fixable_issues"] = []
        self.assertIn("flawed verdict needs at least one fixable issue", cv.check(self.flawed))

    def test_message_leads_with_verdict(self):
        self.garbage["message"] = "Nice work overall. Sadly it is garbage because it only hits /health."
        self.assertIn("message must lead with 'garbage' as its first verdict word", cv.check(self.garbage))

    def test_message_must_not_contradict_verdict(self):
        v = copy.deepcopy(self.flawed)
        v.update(verdict="sound", fixable_issues=[], message="This change is unsound.")
        self.assertIn("message must lead with 'sound' as its first verdict word", cv.check(v))

    def test_first_verdict_word_decides(self):
        for message in ("This is flawed: it is not garbage.", "This is not garbage.", "This isn't garbage."):
            with self.subTest(message):
                self.garbage["message"] = message
                self.assertIn("message must lead with 'garbage' as its first verdict word", cv.check(self.garbage))

    def test_verdict_after_semicolon_counts(self):
        self.garbage["message"] = "I checked the report closely; it is garbage because it only hits /health."
        self.assertEqual(cv.check(self.garbage), [])

    def test_schema_rejects_unknown_category_and_fields(self):
        self.garbage["fatal_flaws"][0]["category"] = "ugly"
        self.garbage["mood"] = "angry"
        errors = cv.check(self.garbage)
        self.assertTrue(any("'ugly' is not one of" in e for e in errors))
        self.assertIn("$: unexpected field mood", errors)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = dict(self.garbage, fatal_flaws=[])
            bad_path = Path(tmp) / "bad.json"
            bad_path.write_text(json.dumps(bad), encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(cv.main([str(EXAMPLES / "garbage-agent-benchmark.json")]), 0)
                self.assertEqual(cv.main([str(bad_path)]), 1)
            binary = Path(tmp) / "binary.json"
            binary.write_bytes(b"\xff\xfe{")
            with redirect_stderr(io.StringIO()):
                self.assertEqual(cv.main([str(Path(tmp) / "missing.json")]), 2)
                self.assertEqual(cv.main([str(binary)]), 2)


if __name__ == "__main__":
    unittest.main()

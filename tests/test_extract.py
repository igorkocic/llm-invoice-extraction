import json, sys, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import extract

GOOD = {"invoice_number": "A1", "vendor": "V", "issue_date": "2026-01-02", "subtotal": 10, "tax": 1.9, "total": 11.9}


class ExtractTest(unittest.TestCase):
    def test_validate(self):
        self.assertEqual(extract.validate(GOOD), [])
        self.assertTrue(extract.validate({**GOOD, "total": 12}))
        self.assertTrue(extract.validate({**GOOD, "issue_date": "02/01/2026"}))
        self.assertTrue(extract.validate({}))

    def test_llm_call_and_cost(self):
        def create(stop):
            return lambda **kw: NS(stop_reason=stop, usage=NS(input_tokens=1_000_000, output_tokens=1_000_000),
                                   content=[NS(type="text", text=json.dumps(GOOD))])
        row, cost = extract.llm(NS(messages=NS(create=create("end_turn"))))("x")
        self.assertEqual(row, GOOD)
        self.assertAlmostEqual(cost, 0.60)
        self.assertEqual(extract.llm(NS(messages=NS(create=create("max_tokens"))))("x")[0], {})

    def test_baseline_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = extract.run(ROOT / "data", extract.baseline, Path(tmp) / "r.csv")
        self.assertEqual((r["documents"], r["field_accuracy"], r["flagged_for_review"]), (5, 0.4, 3))


if __name__ == "__main__":
    unittest.main()

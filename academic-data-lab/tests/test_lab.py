"""Tests use artificial classroom observations only."""
import json
import statistics
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

import lab


class TestCSV(unittest.TestCase):
    def check(self, raw):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text(raw, encoding="utf-8")
            return lab.read_demo(path)

    def test_valid(self):
        self.assertEqual(self.check("sample_id,temperature_c\nA,20.5\n"), [20.5])

    def test_headers(self):
        with self.assertRaises(ValueError):
            self.check("a,b\nA,20\n")

    def test_empty(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\n")

    def test_duplicate_ids(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\nA,20\nA,21\n")

    def test_blank_id(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\n,20\n")

    def test_missing_cell(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\nA\n")

    def test_extra_cell(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\nA,20,21\n")

    def test_bad_number(self):
        with self.assertRaises(ValueError):
            self.check("sample_id,temperature_c\nA,hello\n")

    def test_nonfinite(self):
        for token in ("nan", "inf", "-inf"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                self.check(f"sample_id,temperature_c\nA,{token}\n")

    def test_example_bounds(self):
        for token in ("-1", "51"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                self.check(f"sample_id,temperature_c\nA,{token}\n")


class TestReport(unittest.TestCase):
    def test_average(self):
        self.assertEqual(lab.describe([21, 22, 23, 24, 25, 26])["mean"], 23.5)

    def test_median(self):
        self.assertEqual(lab.describe([20, 21, 25])["median"], 21)

    def test_sample_stdev(self):
        self.assertEqual(lab.describe([21, 22, 23])["sample_stdev"], 1.0)

    def test_single_observation(self):
        self.assertIsNone(lab.describe([21])["sample_stdev"])
        self.assertIn("Hesaplanamaz", lab.markdown_report(lab.describe([21])))

    def test_empty_statistics(self):
        with self.assertRaises(ValueError):
            lab.describe([])

    def test_provenance(self):
        self.assertEqual(lab.describe([21])["provenance"], "synthetic_educational_example")
        self.assertIn("gerçek ölçüm değildir", lab.markdown_report(lab.describe([21])))

    def test_chart_well_formed(self):
        root = ElementTree.fromstring(lab.chart_svg([21, 22]))
        self.assertTrue(root.tag.endswith("svg"))
        self.assertIn("gerçek ölçüm değildir", lab.chart_svg([21, 22]))

    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "output"
            summary = lab.run(path)
            self.assertEqual(summary["count"], 6)
            self.assertEqual(json.loads((path / "summary.json").read_text(encoding="utf-8")), summary)
            self.assertEqual({p.name for p in path.iterdir()}, {"summary.json", "report.md", "chart.svg"})
            self.assertAlmostEqual(summary["sample_stdev"], statistics.stdev([21, 22, 23, 24, 25, 26]), places=4)


if __name__ == "__main__":
    unittest.main()

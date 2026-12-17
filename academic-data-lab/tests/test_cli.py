"""Reproducibility and error-path tests for the standalone classroom exercise."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

import lab


class TestCLI(unittest.TestCase):
    def invoke(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(lab.ROOT / "lab.py"), *map(str, args)],
            cwd=cwd, capture_output=True, text=True, encoding="utf-8",
            timeout=10,
        )

    def test_cli_help(self):
        result = self.invoke("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--output", result.stdout)

    def test_cli_unknown_argument(self):
        result = self.invoke("--not-an-option")
        self.assertEqual(result.returncode, 2)

    def test_cli_from_other_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "example reports"
            result = self.invoke("--output", out, cwd=directory)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads((out / "summary.json").read_text(encoding="utf-8"))["count"], 6)

    def test_cli_file_as_output(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "not-a-folder"
            target.write_text("unchanged", encoding="utf-8")
            result = self.invoke("--output", target)
            self.assertEqual(result.returncode, 2)
            self.assertIn("Hata:", result.stderr)
            self.assertEqual(target.read_text(encoding="utf-8"), "unchanged")

    def test_reproducible_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / "one", Path(directory) / "two"
            lab.run(first)
            lab.run(second)
            for name in ("summary.json", "report.md", "chart.svg"):
                with self.subTest(name=name):
                    self.assertEqual((first / name).read_bytes(), (second / name).read_bytes())

    def test_svg_and_summary_consistency(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            report = lab.run(out)
            svg = ElementTree.parse(out / "chart.svg").getroot()
            bars = [el for el in svg.iter() if el.tag.endswith("rect") and el.get("fill") == "#276680"]
            self.assertEqual(len(bars), report["count"])

    def test_csv_utf8_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.csv"
            path.write_text("sample_id,temperature_c\nA,21\n", encoding="utf-8-sig")
            self.assertEqual(lab.read_demo(path), [21.0])

    def test_demo_exact_statistics(self):
        result = lab.describe(lab.read_demo(lab.DEMO))
        self.assertEqual(
            (result["count"], result["mean"], result["median"], result["minimum"], result["maximum"], result["sample_stdev"]),
            (6, 23.5, 23.5, 21.0, 26.0, 1.8708),
        )


if __name__ == "__main__":
    unittest.main()

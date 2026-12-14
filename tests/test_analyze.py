import tempfile
import unittest
from pathlib import Path

from analyze import load_lines, summarize


class AnalyzeTest(unittest.TestCase):
    def test_load_and_summarize_sample_data(self):
        lines = load_lines(Path("data/linhas.csv"))
        summary = summarize(lines)

        self.assertEqual(summary["total_passengers"], 6100)
        self.assertEqual(summary["total_delays"], 45)
        self.assertEqual(summary["worst"]["linha"], "D")
        self.assertEqual(summary["best"]["linha"], "E")
        self.assertAlmostEqual(summary["overall_rate"], 7.377049180327869)
        self.assertEqual(round(summary["top_two_share"]), 78)

    def test_duplicate_lines_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.csv"
            path.write_text(
                "linha,passageiros,atrasos\n"
                "A,100,2\n"
                "A,200,3\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Linha duplicada"):
                load_lines(path)

    def test_negative_values_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "negative.csv"
            path.write_text(
                "linha,passageiros,atrasos\n"
                "A,100,-1\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Valores negativos"):
                load_lines(path)


if __name__ == "__main__":
    unittest.main()

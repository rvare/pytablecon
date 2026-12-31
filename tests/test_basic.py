import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class TsvToCsvTest(unittest.TestCase):
    def test_special_characters(self) -> None:
        """Preserve literal TSV fields that need quoting in CSV."""
        script = Path(__file__).resolve().parents[1] / "pytablecon" / "main.py"
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "people.tsv.sample.tsv"
            source.write_text(
                'name\tnote\tcity\nDoe, Jane\t"hello"\t東京\n李\t\t',
                encoding="utf-8",
            )
            subprocess.run(
                [sys.executable, str(script), "-c", source.name],
                cwd=folder, check=True,
            )
            with source.with_suffix(".csv").open(
                newline="", encoding="utf-8"
            ) as output:
                self.assertEqual(list(csv.reader(output)), [
                    ["name", "note", "city"],
                    ["Doe, Jane", '"hello"', "東京"],
                    ["李", "", ""],
                ])

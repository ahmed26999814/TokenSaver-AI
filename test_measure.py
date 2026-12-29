import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from measure import compare

class Measurement(unittest.TestCase):
    def test_empty(self):
        self.assertIsNone(compare("", "new", len)["percent_saved"])

    def test_growth(self):
        self.assertEqual(compare("a", "abc", len)["percent_saved"], -200)

    def test_arabic(self):
        self.assertEqual(compare("سلام", "سل", len)["percent_saved"], 50)

    def test_overhead(self):
        with tempfile.TemporaryDirectory() as t:
            paths = [Path(t)/str(i) for i in range(3)]
            for f, s in zip(paths, ["12345", "12", "x"]):
                f.write_text(s, encoding="utf-8")
            result = subprocess.check_output([sys.executable, str(Path(__file__).with_name("measure.py")),
                                              *paths[:2], "--overhead", paths[2]])
            self.assertEqual(json.loads(result)["percent_saved"], 40)

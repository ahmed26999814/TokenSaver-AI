import unittest
import subprocess
import sys
from tempfile import TemporaryDirectory
from pathlib import Path
from compact import select

class Compact(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(list(select(["a","ب","c"],["2-3","1-2"])),["1: a\n","2: ب\n","3: c\n"])
    def test_gap(self):
        self.assertIn("...\n",list(select(["a","b","c"],["1","3"])))
    def test_bounds(self):
        for r in ["0","2-1","4"]:
            with self.assertRaises(ValueError):
                list(select(["a","b"],[r]))
    def test_diff(self):
        with TemporaryDirectory() as tmp:
            a,b=Path(tmp)/"a",Path(tmp)/"b"
            a.write_text("unchanged\na")
            b.write_text("unchanged\nb")
            out=subprocess.check_output([sys.executable,str(Path(__file__).with_name("compact.py")),"diff",a,b,"-C","0"],text=True)
            self.assertIn("-a\n+b",out)
            self.assertNotIn("unchanged",out)

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(name, *args, data=""):
    return subprocess.run([sys.executable, str(ROOT/(name+".py")), *args],
                          input=data, text=True, capture_output=True)

class Tools(unittest.TestCase):
    def test_symbol(self):
        self.assertEqual(run("focus","auto","sum2",data="# test\ndef sum2(): pass").stdout.strip(),"2")

    def test_duplicate(self):
        self.assertIn("2 x",run("focus","auto","x",data="function x(){}\nfunction x(){}").stdout)

    def test_error(self):
        p=run("brief",sys.executable,"-c","print('noise'*500);print('fatal: test');exit(7)")
        self.assertEqual(p.returncode,7)
        self.assertIn("fatal: test",p.stdout)

    def test_table(self):
        rows=[{"example_column":i,"other_column":None} for i in range(25)]
        result=json.loads(run("focus","table",data=json.dumps(rows)).stdout)
        self.assertEqual([dict(zip(result["fields"],r)) for r in result["rows"]],rows)

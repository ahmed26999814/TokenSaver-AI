import unittest,json
from lossless import pack,unpack,choose
class Lossless(unittest.TestCase):
    def test_runs(self):
        for i in range(60):
            with self.subTest(i=i):
                s=("خطأ / error / erreur "+str(i)+"\r\n")*100+"success\n"
                self.assertEqual(unpack(pack(s)[1]),s)
                self.assertEqual(choose(s,overhead=10),pack(s)[1])
    def test_table(self):
        for i in range(60):
            with self.subTest(i=i):
                rows=[{"name":"أحمد","passed":False,"number":j,"details":{"a":i,"b":None}} for j in range(50)]
                s=json.dumps(rows,ensure_ascii=False)
                self.assertEqual(json.loads(unpack(pack(s)[2])),rows)
    def test_small(self):
        for s in ('hi','مرحبا','bonjour','{"a":1}',"x\r\n","", "لا تحذف رقم 123"):
            self.assertEqual(choose(s),s)
    def test_duplicate(self):
        self.assertEqual(len(pack('[{"x":1,"x":2}]')),2)
    def test_overhead(self):
        s="hello\n"*200
        self.assertEqual(choose(s,overhead=len(s)),s)

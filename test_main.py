import unittest
from main import keywords,search
class Test(unittest.TestCase):
    def test_search(self):
        self.assertEqual(search("Python works. Hello.","python"),["Python works."])
    def test_keywords(self):
        self.assertEqual(keywords("Python Python and Java")[0],("python",2))

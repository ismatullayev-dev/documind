import unittest
from document_analysis import analyze
from document_search import search

class DocumentTests(unittest.TestCase):
    def test_words(self):
        self.assertEqual(analyze("Python python code")["words"],3)
    def test_search(self):
        self.assertEqual(search("one\nPython","python")[0]["line"],2)
        self.assertEqual(search("one","missing"),[])

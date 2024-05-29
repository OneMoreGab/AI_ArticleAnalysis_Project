""" This module contains the unit tests for the ArticleAnalyzer class."""
import unittest
from AIAnalysis import AIAnalysis

class TestAIAnalysis(unittest.TestCase):
    def setUp(self):
        self.ai_analysis = AIAnalysis()

    def test_analyze(self):
        prompt = "The article is about"
        result = self.ai_analysis.analyze(prompt)
        self.assertIsNotNone(result)

if __name__ == '__main__':
    unittest.main()
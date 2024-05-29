""" This module contains the unit tests for the ArticleAnalyzer class."""
import unittest
from ArticleAnalyzer import ArticleAnalyzer

class TestArticleAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = ArticleAnalyzer('demo_article.txt', 'demo_words_3000.txt', 'demo_words_ignore.txt')

    def test_analyze(self):
        self.analyzer.analyze()
        self.assertIsNotNone(self.analyzer.get_image_path())
        self.assertIsNotNone(self.analyzer.get_report_path())

if __name__ == '__main__':
    unittest.main()
""" Controller class for the application. """
from PySide6.QtWidgets import QMessageBox
from ArticleAnalyzer import ArticleAnalyzer

class MyController:
    def __init__(self, view):
        self.view = view

    def on_start_analysis(self):
        """ Handle the start of analysis when the button is clicked. """
        article_path = self.view.txt_article.text()
        corpus_path = self.view.txt_corpus.text()
        ignore_path = self.view.txt_ignore.text()

        if not article_path or not corpus_path or not ignore_path:
            QMessageBox.critical(self.view, "Error", "Please select all files before starting the analysis.")
            return

        # Create an instance of the analyzer and run the analysis
        analyzer = ArticleAnalyzer(article_path, corpus_path, ignore_path)
        analyzer.analyze()
        QMessageBox.information(self.view, "Success", "Analysis complete!")
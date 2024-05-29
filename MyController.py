""" This module contains the view class for the Document Analysis Tool. """
import os
import time

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, Qt, QPalette, QTextCursor
from PySide6.QtWidgets import (QFileDialog,
                               QMessageBox, QProgressDialog)

from AIAnalysis import AIAnalysis, AnalysisThread
from ArticleAnalyzer import ArticleAnalyzer
from my_logger import logger


class MyController:
    def __init__(self, view):
        self.view = view

    def on_browse_button(self, text_field):
        """ Handle the file browsing and selection. """
        file_name, _ = QFileDialog.getOpenFileName(self.view, "Open Text File", "", "Text Files (*.txt)")
        if file_name:
            text_field.setText(file_name)
            if text_field == self.view.txt_article:
                self.view.config['last_files']['txt_article'] = file_name
            elif text_field == self.view.txt_corpus:
                self.view.config['last_files']['txt_corpus'] = file_name
            elif text_field == self.view.txt_ignore:
                self.view.config['last_files']['txt_ignore'] = file_name
            with open(self.view.config_file, 'w') as f:
                self.view.config.write(f)

    def ini_analysis(self):
        """ Initialize the analysis process. """
        self.view.log_view.clear()
        self.view.image_label.clear()
        article_path = self.view.txt_article.text()
        corpus_path = self.view.txt_corpus.text()
        ignore_path = self.view.txt_ignore.text()

        if not article_path or not corpus_path or not ignore_path:
            QMessageBox.critical(self.view, "Error", "Please select all files before starting the analysis.")
            return

        # Create an instance of the analyzer and run the analysis
        analyzer = ArticleAnalyzer(article_path, corpus_path, ignore_path)
        analyzer.analyze()

        self.view.image_path = analyzer.get_image_path()
        self.view.report_path = analyzer.get_report_path()

    def on_start_analysis(self):
        """ Handle the start of analysis when the button is clicked. """
        logger.info("Start analysis button clicked")
        self.ini_analysis()

        # Display the log in the QTextEdit
        self.view.log_view.setPlainText("start to log")

        # Display the image in the QLabel
        pixmap = QPixmap(self.view.image_path)
        self.view.image_label.setPixmap(pixmap.scaled(800, 600, Qt.KeepAspectRatio))
        self.view.image_label.raise_()

        QMessageBox.information(self.view, "Success", "Analysis complete!")

    def on_clear_fields(self):
        """ Clear the content of the text fields. """
        logger.info("Clear fields button clicked")
        self.view.log_view.clear()
        self.view.txt_article.clear()
        self.view.txt_corpus.clear()
        self.view.txt_ignore.clear()

        self.view.config['last_files']['txt_article'] = ''
        self.view.config['last_files']['txt_corpus'] = ''
        self.view.config['last_files']['txt_ignore'] = ''
        with open(self.view.config_file, 'w') as f:
            self.view.config.write(f)

    def on_open_report(self):
        """ Open the generated report. """
        # Open the generated report
        if os.path.exists(self.view.report_path):
            os.system(f"open {self.view.report_path}")
        else:
            QMessageBox.critical(self.view, "Error", "The report does not exist.")
        logger.info("Open report button clicked")

    def analyze_key_words(self, frequency_analysis_result):
        # Here you can use AI to analyze the keywords and words to remember
        # This is just a placeholder for the actual AI analysis code
        key_words = [word for word, frequency in frequency_analysis_result.items() if frequency > 10]
        words_to_remember = [word for word, frequency in frequency_analysis_result.items() if frequency > 5]

        return key_words, words_to_remember

    def set_progress(self, total_time):

        # Create a QProgressDialog instance
        progress = QProgressDialog("Analyzing...", None, 0, 100, self.view)
        progress.setWindowModality(Qt.WindowModal)

        # Simulate progress
        for i in range(101):
            progress.setValue(i)

            # Break if the cancel button was clicked
            if progress.wasCanceled():
                break

            # Delay to simulate long-running task
            time.sleep(total_time/ 100)

        # Close the progress dialog
        progress.close()

    def on_ai_analysis(self):
        """ Handle the AI analysis button click. """
        # clean the image view
        self.view.image_label.clear()
        self.view.log_view.clear()
        # set the font color to yellow
        palette = self.view.log_view.palette()
        palette.setColor(QPalette.Text, Qt.yellow)
        self.view.log_view.setPalette(palette)

        cursor = self.view.log_view.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.view.log_view.setTextCursor(cursor)

        ai_analysis = AIAnalysis()
        self.analysis_thread = AnalysisThread(ai_analysis, self.view.txt_article.text())
        self.analysis_thread.analysis_done.connect(self.on_analysis_done)
        self.analysis_thread.start()

        self.set_progress(15)

    def on_analysis_done(self, analysis_result):
        self.view.log_view.setPlainText(analysis_result)
        self.view.log_view.raise_()
        cursor = self.view.log_view.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.view.log_view.setTextCursor(cursor)
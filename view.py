""" This module contains the view class for the Document Analysis Tool. """
import configparser
import os
from PySide6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, QGridLayout, QFileDialog,
                               QMessageBox, QTextEdit)
from PySide6.QtGui import QPixmap, Qt, QBrush, QPalette, QTextDocument, QTextCursor, QTextBlockFormat
from MyController import MyController
from config import GlobalConfig

class DragDropLineEdit(QLineEdit):
    """ A custom QLineEdit that accepts drag and drop events."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        url = event.mimeData().urls()[0]
        self.setText(url.toLocalFile())


class MyView(QWidget):
    def __init__(self, config):
        """ Initialize the view."""
        super().__init__()
        self.config = config
        self.txt_ignore = None
        self.txt_article = None
        self.txt_corpus = None
        self.log_view = None
        self.image_path = None
        self.controller = MyController(self)
        self.report_path = ''
        self.config_file = GlobalConfig.CONFIG_FILE_PATH
        self.setWindowTitle("Document Analysis Tool")
        self.resize(GlobalConfig.UI_WIDTH, GlobalConfig.UI_HEIGHT)
        self.image_label = QLabel()  # Add this line
        self.init_ui()  # Initialize the UI

    def ini_config(self):
        """ Initialize the configuration file. """
        self.config = configparser.ConfigParser()
        if not os.path.exists(self.config_file):
            self.config['last_files'] = {'txt_article': '', 'txt_corpus': '', 'txt_ignore': ''}
            with open(self.config_file, 'w') as f:
                self.config.write(f)
        else:
            self.config.read(self.config_file)
            if 'last_files' not in self.config:
                self.config['last_files'] = {'txt_article': '', 'txt_corpus': '', 'txt_ignore': ''}
                with open(self.config_file, 'w') as f:
                    self.config.write(f)

    def init_ui(self):
        """ Initialize the UI components."""
        # Setup UI components
        grid = QGridLayout(self)

        # Row 0: Log view and image display
        # Add a QTextEdit for displaying logs
        grid.addWidget(self.image_label, 0, 0, 1, 5)  # Add this line to add the label to your layout

        self.log_view = QTextEdit()
        self.log_view.setReadOnly(True)
        self.log_view.setPlaceholderText("Analysis log will be displayed here.")
        self.log_view.setStyleSheet("border: 1px solid gray;")
        grid.addWidget(self.log_view, 0, 0, 1, 5)


        # Row 1: Article file selection
        lbl_article = QLabel("Select Article File:")  # Create a label
        self.txt_article = DragDropLineEdit(self.config['last_files']['txt_article'])  # Create a text field
        btn_article = QPushButton("Browse...")  # Create a button
        btn_article.clicked.connect(lambda: self.controller.on_browse_button(self.txt_article))  # Connect the button to a function
        grid.addWidget(lbl_article, 1, 0, 1, 1)  # Increase the row index by 1
        grid.addWidget(self.txt_article, 1, 1, 1, 3)  # Increase the row index by 1
        grid.addWidget(btn_article, 1, 4, 1, 1)  # Increase the row index by 1

        # Row 2: Corpus file selection
        lbl_corpus = QLabel("Import Corpus File:")
        self.txt_corpus = DragDropLineEdit(self.config['last_files']['txt_corpus'])
        btn_corpus = QPushButton("Browse...")
        btn_corpus.clicked.connect(lambda: self.controller.on_browse_button(self.txt_corpus))
        grid.addWidget(lbl_corpus, 2, 0, 1, 1)
        grid.addWidget(self.txt_corpus, 2, 1, 1, 3)
        grid.addWidget(btn_corpus, 2, 4, 1, 1)

        # Row 3: Ignore words file selection
        lbl_ignore = QLabel("Import Ignore Words File:")
        self.txt_ignore = DragDropLineEdit(self.config['last_files']['txt_ignore'])
        btn_ignore = QPushButton("Browse...")
        btn_ignore.clicked.connect(lambda: self.controller.on_browse_button(self.txt_ignore))
        grid.addWidget(lbl_ignore, 3, 0, 1, 1)
        grid.addWidget(self.txt_ignore, 3, 1, 1, 3)
        grid.addWidget(btn_ignore, 3, 4, 1, 1)

        # Row 4: Analysis
        btn_open_report = QPushButton("AI Analysis")
        btn_open_report.clicked.connect(self.controller.on_ai_analysis)
        btn_open_report.setStyleSheet("background-color: cyan; color: black; }")

        grid.addWidget(btn_open_report, 4, 0, 1, 1)

        # Row 4: Open Report button
        btn_open_report = QPushButton("Open Report")
        btn_open_report.clicked.connect(self.controller.on_open_report)
        grid.addWidget(btn_open_report, 4, 1, 1, 1)

        # Row 4: Clear fields button
        btn_clear = QPushButton("Clear Fields")
        btn_clear.clicked.connect(self.controller.on_clear_fields)
        grid.addWidget(btn_clear, 4, 2, 1, 1)

        # Row 4: Start analysis button
        btn_start = QPushButton("Start Analysis")
        btn_start.setStyleSheet("background-color: yellow; color: black; }")

        btn_start.clicked.connect(self.controller.on_start_analysis)
        grid.addWidget(btn_start, 4, 3, 1, 2)

        # Set layout
        self.setLayout(grid)

    def load_image(self, image_path):
        """ Load and display an image in the QLabel. """

        # Load the image
        pixmap = QPixmap(image_path)

        # Insert the image into QTextEdit
        document: QTextDocument = self.log_view.document()
        cursor: QTextCursor = self.log_view.textCursor()
        cursor.movePosition(QTextCursor.Start)
        cursor.insertImage(pixmap.toImage())

        # Center the image
        block_format = QTextBlockFormat()
        block_format.setAlignment(Qt.AlignCenter)
        cursor.mergeBlockFormat(block_format)
""" Main module to start the application. """
import sys
from PySide6.QtWidgets import QApplication
from my_logger import logger
from config import GlobalConfig
from view import MyView
from MyController import MyController

if __name__ == "__main__":
    logger.info("info Application started.**********")
    app = QApplication(sys.argv)
    app.setStyleSheet("""
        QWidget {
            background-color: #000033;
            color: #FFFFFF;
        }
        QPushButton {
            background-color: #000066;
            border: none;
            color: #FFFFFF;
            padding: 5px;
        }
        QPushButton:hover {
            background-color: #000099;
        }
        QPushButton:pressed {
            background-color: orange;
        }
        QTextEdit {
            background-color: #000033;
            color: #FFFFFF;
        }
        QMainWindow {
            color: #FFFFFF;
        }
    """) # set the style sheet for the application
    config = GlobalConfig.ini_config()
    view = MyView(config)
    controller = MyController(view)
    view.show()
    sys.exit(app.exec())
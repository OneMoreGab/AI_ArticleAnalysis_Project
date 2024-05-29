""" This file contains the global configuration of the application."""
import os
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
from singleton_decorator import singleton

@singleton
class Logger:
    """Singleton class to handle logging.
       example:
         logger = Logger()
         logger.log("This is a log message")
    """
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
        log_dir = 'log'
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        log_file = os.path.join(log_dir, f'{datetime.now().strftime("%Y_%m_%d_%H_%M_%S")}.log')
        handler = RotatingFileHandler(log_file, maxBytes=1*1024*1024, backupCount=5)
        formatter = logging.Formatter('%(asctime)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def log(self, message):
        """Log the message."""
        self.logger.info(message)
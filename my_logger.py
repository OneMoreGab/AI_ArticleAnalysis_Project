""" This module is used to create a logger for the project. The logger will write logs to the log folder.
    Example:
        from my_logger import logger
        logger.info("This is an info message")
        logger.error("This is an error message")
        logger.warning("This is a warning message")
        logger.debug("This is a debug message")
"""
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
import os

MAX_BYTES = 1*1024*1024 # 1MB
BACKUP_COUNT = 5 # 5 backup files

# create logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)  # make sure the logger's level is set to DEBUG

# create a folder to store logs
if not os.path.exists('log'):
    os.makedirs('log')

# create a file handler
log_file = os.path.join('log', f'{datetime.now().strftime("%Y_%m_%d_%H_%M_%S")}.log')
fh = RotatingFileHandler(log_file, maxBytes=MAX_BYTES, backupCount=BACKUP_COUNT)
fh.setLevel(logging.DEBUG)  # 将handler的级别也设置为DEBUG

# define the formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)

# add the handler to the logger
logger.addHandler(fh)
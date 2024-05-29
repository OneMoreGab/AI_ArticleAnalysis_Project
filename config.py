""" This module contains the GlobalConfig class. """
import configparser
import os


class GlobalConfig:
    UI_WIDTH = 850
    UI_HEIGHT = 637.5
    CONFIG_FILE_PATH = 'last_files.ini'
    LOG_FILE_PATH = 'application.log'

    @staticmethod
    def ini_config():
        """ Initialize the configuration file. """
        config = configparser.ConfigParser()
        if not os.path.exists(GlobalConfig.CONFIG_FILE_PATH):
            config['last_files'] = {'txt_article': '', 'txt_corpus': '', 'txt_ignore': ''}
            with open(GlobalConfig.CONFIG_FILE_PATH, 'w') as f:
                config.write(f)
        else:
            config.read(GlobalConfig.CONFIG_FILE_PATH)
            if 'last_files' not in config:
                config['last_files'] = {'txt_article': '', 'txt_corpus': '', 'txt_ignore': ''}
                with open(GlobalConfig.CONFIG_FILE_PATH, 'w') as f:
                    config.write(f)
        return config

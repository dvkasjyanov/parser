import os
from dotenv import load_dotenv

from examples.w4classes.singleton import Singleton


# Тестировать на наличие только одного экземляра не считаю нужным, так как Config наследуется от Singleton
class Config(metaclass=Singleton):
    def __init__(self):
        load_dotenv()
        self.source_type = os.environ.get('SOURCE_TYPE', 'local')

        self.input_dir = os.environ.get('INPUT_DIR', 'data/cv_examples')
        self.test_data_dir = os.environ.get('TEST_DATA_DIR', 'data/test_data')
        self.output_dir = os.environ.get('OUTPUT_DIR', 'output/')

        self.log_dir = os.environ.get('LOG_DIR', 'logs/')
        self.log_file = os.environ.get('LOG_FILE', "logs/doc_parser.log")
        self.log_test_file = os.environ.get('LOG_TEST_FILE', "logs/log_test_file.log")
        self.log_level = os.environ.get('LOG_LEVEL', "INFO")
        self.log_format = os.environ.get('LOG_FORMAT', "{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}")

        self.mail_username = os.environ.get('MAIL_USERNAME', 'it2go.development@gmail.com')
        self.mail_password = os.environ.get('MAIL_PASSWORD', 'oivg irga ymdq yrsn')
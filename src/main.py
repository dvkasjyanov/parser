from pprint import pprint  # pragma: no cover

import argparse
import threading
import time

from utils.config import Config
from parser.parser import Parser
from database.database import Database

from utils.logger import create_logger


if __name__ == "__main__":

    config = Config()

    logger = create_logger(
        logfile_name=config.log_file, level=config.log_level, format=config.log_format
    )

    # def clear_output_dir():  # pragma: no cover
    #     """Очистка папки (для удобства и наглядности)"""
    #     for f in os.listdir(config.output_dir):
    #         os.remove(os.path.join(config.output_dir, f))

    # clear_output_dir()

    database = Database()
    database._delete_everything()

    parser = Parser(config)
    parser.parse_docs()

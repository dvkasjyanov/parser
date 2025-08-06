from utils.config import Config

from parser.parser import Parser
from utils.logger import create_logger


if __name__ == '__main__':

    config = Config()

    logger = create_logger(
        logfile_name=config.log_file,
        level=config.log_level,
        format=config.log_format
    )

    parser = Parser(config)
    parser.parse_docs(config.output_dir)
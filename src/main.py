import os
from dotenv import load_dotenv

from parser.parser import Parser
from utils.logger import create_logger


if __name__ == '__main__':  # pragma: no cover

    load_dotenv()
    input_dir = os.environ.get('INPUT_DIR', 'data/cv_examples')
    output_dir = os.environ.get('OUTPUT_DIR', 'output/')
    log_dir = os.environ.get('LOG_DIR', 'logs/')

    logger = create_logger(os.path.join(log_dir, 'doc_parser.log'))

    parser = Parser()
    parser.parse_docs(input_dir, output_dir)
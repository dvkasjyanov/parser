import argparse
import time
import threading

from parser.parser import Parser
from utils.config import Config
from utils.logger import create_logger

# from source.base import BaseSource
# from source.imap import IMAPSource
# from source.telegram import TelegramSource

if __name__ == "__main__":

    logger = create_logger(
        logfile_name="logs/doc_parser.log",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    )

    # Родительский парсер с общими параметрами
    parent_parser = argparse.ArgumentParser(add_help=False)
    parent_parser.add_argument(
        "--output",
        choices=["json", "db"],
        default="json",
        help="Куда сохранять данные: json (по умолчанию) или БД",
    )

    cli_parser = argparse.ArgumentParser(description="CLI для парсера")
    subparsers = cli_parser.add_subparsers(dest="command", required=True)

    # parse-local с родителем
    local_parser = subparsers.add_parser(
        "parse-local",
        help="Парсинг файлов в локальной директории",
        parents=[parent_parser],
    )
    local_parser.add_argument("--path", help="Путь к локальной директории")

    # parse-imap с родителем
    imap_parser = subparsers.add_parser(
        "parse-imap", help="Парсинг почты", parents=[parent_parser]
    )
    imap_parser.add_argument("--new", action="store_true", help="Парсить только новые")

    # parse-telegram с родителем
    telegram_parser = subparsers.add_parser(
        "parse-telegram", help="Парсинг Telegram", parents=[parent_parser]
    )
    telegram_parser.add_argument(
        "--new", action="store_true", help="Парсить только новые"
    )

    args = cli_parser.parse_args()

    # listen
    listen_parser = subparsers.add_parser("listen", help="Прослушка почты и телеги")
    listen_parser.add_argument(
        "--new", action="store_true", help="Парсить только новые"
    )

    args = cli_parser.parse_args()

    config = Config()

    if args.output:
        config.save_regime = args.output

    if args.command == "parse-local":
        config.source_type = "local"
        if args.path:
            config.input_dir = args.path
        Parser(config).parse_docs()

    elif args.command == "parse-imap":
        config.source_type = "imap"
        config.new_only = args.new
        Parser(config).parse_docs()

    elif args.command == "parse-telegram":
        config.source_type = "telegram"
        config.new_only = args.new
        Parser(config).parse_docs()

import argparse
import os
from dotenv import load_dotenv

from utils.singleton import Singleton


class Config(metaclass=Singleton):
    """
    Класс, вытягивающий переменные окружения из файла .env.

    Существует только в единственном экземпляре (метакласс - синглетон);
    это гарантирует неизменность настроек на время исполнения программы.
    """

    # def override(self, args: argparse.Namespace):
    #     """Заменяет значения, указанные как аргументы CLI."""
    #     for key, value in vars(args).items():
    #         if value is not None:  # Заменяем только явно переданные
    #             setattr(self, key, value)

    def __init__(self):  # pragma: no cover
        load_dotenv()

        # Тип источника данных.
        self.source_type = os.environ.get("SOURCE_TYPE", "local")

        # Брать только новые файлы (True) или все (False). По умолчанию все.
        self.new_only = os.environ.get("NEW_ONLY", False)

        # Обработка файлов .docx и .pdf, архивов .zip или всё вместе.
        self.processing_mode = os.environ.get("PROCESSING_MODE", "files")

        # Сохранение в JSON локально или в БД
        self.save_regime = os.environ.get("SAVE_REGIME", "json")

        # Локальные настройки.
        self.input_dir = os.environ.get("INPUT_DIR", "data/cv_examples")
        self.test_data_dir = os.environ.get("TEST_DATA_DIR", "data/test_data")
        self.output_dir = os.environ.get("OUTPUT_DIR", "output/")

        # Настройки логера.
        self.log_dir = os.environ.get("LOG_DIR", "logs/")
        self.log_file = os.environ.get("LOG_FILE", "logs/doc_parser.log")
        self.log_test_file = os.environ.get("LOG_TEST_FILE", "logs/log_test_file.log")
        self.log_level = os.environ.get("LOG_LEVEL", "INFO")
        self.log_format = os.environ.get(
            "LOG_FORMAT", "{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
        )

        # Настройки email.
        self.mail_host = os.environ.get("MAIL_HOST")
        self.mail_folder = os.environ.get("MAIL_FOLDER", "INBOX")
        self.mail_username = os.environ.get("MAIL_USERNAME")
        self.mail_password = os.environ.get("MAIL_PASSWORD")

        # Настройки Telegram.
        self.tg_session_name = os.environ.get("TG_SESSION_NAME")
        self.tg_api_id = os.environ.get("TG_API_ID")
        self.tg_api_hash = os.environ.get("TG_API_HASH")
        self.tg_target = os.environ.get("TG_TARGET")
        self.tg_phone = os.environ.get("TG_PHONE")

        # Параметры БД.
        self.db_name = os.environ.get("DB_NAME", "Parser")
        self.db_host = os.environ.get("DB_HOST", "localhost")
        self.db_user = os.environ.get("DB_USER", "postgres")
        self.db_password = os.environ.get("DB_PASSWORD")
        self.db_port = os.environ.get("DB_PORT", 5432)

        # Параметры LLM
        self.nn_api_key = os.environ.get("NN_API_KEY")
        self.nn_base_url = os.environ.get("NN_BASE_URL")
        self.nn_model_name = os.environ.get("NN_MODEL_KEY")

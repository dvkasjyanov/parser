import os
import json
from loguru import logger

from utils.config import Config
from source.factory import get_source_from_config
from reader.reader import Reader
from extractor.extractor import Extractor
from utils.timer import timer


class Parser:
    """Класс-оркестратор, управляющий работой других модулей.
    Обеспечивает парсинг файлов и сохранение результатов."""

    def __init__(self, config: Config):  # pragma: no cover
        self.config = config

        self.processed_files = 0
        self.failed_files = 0
        self.failed_filepaths = []
        self.total_files = 0

    def save_to_json(self, data_dict: dict, filename: str):
        """Сохраняет словарь в .json файл.

        Args:
            data_dict (dict): Данные для сохранения.
            filename (str): Имя .json файла.
        """

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data_dict, f, ensure_ascii=False, indent=4)

    @timer
    def parse_docs(self):
        """Обрабатывает все файлы в зависимости от источника
        (локально, через email или Telegram) и сохраняет результаты
        в формате json.

        Вызывает функцию pipeline и работает с ее итератором."""

        reader = Reader()  # pragma: no cover
        extractor = Extractor()  # pragma: no cover

        source = get_source_from_config(self.config)  # pragma: no cover

        for filename, file_bytes in source.pypeline():

            try:
                cv_str = reader.read_file(
                    filename, file_bytes
                )  # Читаем житие (CV, или Curriculum Vitae)
                data_dict = extractor.extract_all(cv_str)  # Парсинг

                filename_wo_ext = os.path.splitext(filename)[0]
                output_file_name = f"{filename_wo_ext}.json"
                output_path = os.path.join(self.config.output_dir, output_file_name)

                self.save_to_json(data_dict, output_path)
                self.processed_files += 1
                # logger
                logger.info(f"Файл обработан. Сохранен в: {output_path}")

            except Exception as e:
                self.failed_files += 1
                self.failed_filepaths.append(filename)
                # logger
                logger.error(f"Ошибка при обработке файла {filename}: {e}")

            finally:
                self.total_files += 1

        # logger
        logger.success(
            f"Файлов успешно обработано: {self.processed_files}/{self.total_files}"
        )

        if self.failed_filepaths:
            # logger
            logger.warning(
                f"Файлов с ошибками: {self.failed_files}/{self.total_files}\n \
                Список проблемных файлов:\n"
                + "\n".join(self.failed_filepaths)
            )

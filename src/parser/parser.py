import os
import json
from loguru import logger

from source.factory import get_source_from_config
from reader.reader import Reader
from extractor.extractor import Extractor
from utils.timer import timer


class Parser:

    def __init__(self):  # pragma: no cover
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
    def parse_docs(self, output_dir: str):
        """Обрабатывает все файлы (локальные, email или Telegram) и сохраняет результат в output_dir.

        Args:
            output_dir (str): Путь к директории с результатами.
        """

        reader = Reader()  # pragma: no cover
        extractor = Extractor()  # pragma: no cover

        source = get_source_from_config()  # pragma: no cover

        for filename, file_bytes in source.get_files():
            
            try:
                cv_str = reader.read_file(filename, file_bytes)  # Читаем житие (CV, или Curriculum Vitae)
                data_dict = extractor.extract_all(cv_str)  # Парсинг

                filename_wo_ext, _ = os.path.splitext(filename)
                output_file_name = f"{filename_wo_ext}.json"
                output_path = os.path.join(output_dir, output_file_name)

                self.save_to_json(data_dict, output_path)
                self.processed_files += 1
                self.total_files += 1
                # logger
                logger.info(f'Файл обработан. Сохранен в: {output_path}')

            except Exception as e:
                self.failed_files += 1
                self.total_files += 1
                self.failed_filepaths.append(filename)
                # logger
                logger.error(f"Ошибка при обработке файла {filename}: {e}")  

        # logger
        logger.success(f"Файлов успешно обработано: {self.processed_files}/{self.total_files}")
        
        if self.failed_filepaths:
            # logger
            logger.warning(f"Файлов с ошибками: {self.failed_files}/{self.total_files}")
            logger.warning(f"Файлы с ошибками:\n" + "\n".join(self.failed_filepaths))
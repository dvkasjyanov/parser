import os
from loguru import logger

from extractor.extractor import Extractor
from reader.reader import Reader
from utils.timer import timer


class Parser:

    @timer
    def parse_docs(self, input_dir: str, output_dir: str):
        """Обрабатывает все файлы в input_dir и сохраняет результат в output_dir.

        Args:
            input_dir(str): Путь к директории с данными.
            output_dir(str): Путь к директории с выводами.
        """

        reader = Reader()
        extractor = Extractor()

        self.processed_files = 0
        self.failed_files = 0
        self.failed_filepaths = []
        self.total_files = len(os.listdir(input_dir))

        for file in os.listdir(input_dir):  # Список имён файлов и папок в директории
            input_path = os.path.join(input_dir, file)

            try:
                cv_str = reader.read_file(input_path)  # Читаем житие (CV, или Curriculum Vitae)
                data_dict = extractor.extract_all(cv_str)  # Парсинг

                file_name, _ = os.path.splitext(file)
                output_file_name = f"{file_name}.json"
                output_path = os.path.join(output_dir, output_file_name)

                extractor.save_to_json(data_dict, output_path)
                self.processed_files += 1
                # logger
                logger.info(f'Файл обработан. Сохранен в: {output_path}')

            except Exception as e:
                self.failed_files += 1
                self.failed_filepaths.append(file)
                logger.error(f"Ошибка при обработке файла {file}: {e}")  


        logger.success(f"Файлов успешно обработано: {self.processed_files}/{self.total_files}")
        if self.failed_filepaths:
            logger.warning(f"Файлов с ошибками: {self.failed_files}/{self.total_files}")
            logger.warning(f"Файлы с ошибками:\n" + "\n".join(self.failed_filepaths))  

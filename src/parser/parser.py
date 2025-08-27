import hashlib
import os
import json
from loguru import logger

from utils.config import Config
from source.factory import get_source_from_config
from reader.reader import Reader
from extractor.extractor import Extractor
from database.database import Database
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

    def get_skill_id(self, database: Database, skill: str):
        """Функция для работы со справочником skill.
        Не допускает дублирование записей."""

        sql = "SELECT id FROM skill WHERE name = %s"
        database.cur.execute(sql, (skill,))
        row = database.cur.fetchone()
        if row:
            return row[0]
        else:
            return None

    # TODO: file_bytes: bytes,
    def save_to_db(self, data_dict):
        """Сохранение данных в таблицы БД одной транзакцией."""

        database = Database()
        extractor = Extractor()

        # file_hash = hashlib.sha256(file_bytes).digest()
        # cv_file = {"file_hash": file_hash}
        # TODO: НЕ ЗАБУДЬ УБРАТЬ

        try:
            database.conn.autocommit = False  # ACID: Соблюдаю атомарность транзакций

            applicant = data_dict.get("applicant")
            resume = data_dict.get("resume")
            education_list = data_dict.get("education_list")
            experience_list = data_dict.get("experience_list")
            skill_list = data_dict.get("skill_list")

            applicant_id = database.insert("applicant", applicant)
            # cv_file_id = database.insert("cv_file", cv_file)
            resume_id = database.insert("resume", resume, applicant_id=applicant_id)
            # TODO: cv_file_id=cv_file_id

            for experience in experience_list:
                database.insert("experience", experience, resume_id=resume_id)

            for education in education_list:
                database.insert("education", education, resume_id=resume_id)

            for skill in skill_list:

                skill_id = self.get_skill_id(database, skill)
                if skill_id is None:
                    skill_id = database.insert("skill", {"name": skill})

                database.insert(
                    "resume_to_skill", {}, resume_id=resume_id, skill_id=skill_id
                )

            database.conn.commit()  # ACID: Соблюдаю атомарность транзакций
            # logger
            logger.info(f"Файл обработан. Данные успешно записаны в БД.")

        except Exception as e:
            database.conn.rollback()  # ACID: Соблюдаю атомарность транзакций
            # logger
            logger.error(f"Ошибка при записи в БД: {e}")

    @timer
    def parse_docs(self):
        """Обрабатывает все файлы в зависимости от источника
        (локально, через email или Telegram) и сохраняет результаты
        в формате json или в БД.

        Вызывает функцию pipeline и работает с ее итератором."""

        reader = Reader()  # pragma: no cover
        extractor = Extractor()  # pragma: no cover

        source = get_source_from_config(self.config)  # pragma: no cover

        for filename, file_bytes in source.get_files_from_source():

            try:
                cv_str = reader.read_file(
                    filename, file_bytes
                )  # Читаем житие (CV, или Curriculum Vitae)
                raw_parsing = extractor.extract_all(cv_str)  # Парсинг
                data_dict = raw_parsing
                # TODO: ПЕРЕДЕЛАЙ ЭТОТ КОСТЫЛЬ! ИСПРАВЬ EXTRACTOR!

                if self.config.save_regime == "json":
                    filename_wo_ext = os.path.splitext(filename)[0]
                    output_file_name = f"{filename_wo_ext}.json"
                    output_path = os.path.join(self.config.output_dir, output_file_name)
                    self.save_to_json(data_dict, output_path)
                    # logger
                    logger.info(f"Файл обработан. Сохранен в: {output_path}")

                elif self.config.save_regime == "db":
                    data_dict = extractor.split_dict(d=raw_parsing)
                    self.save_to_db(data_dict)

                self.processed_files += 1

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

import os
import json
from loguru import logger

from utils.config import Config
from source.factory import get_source_from_config
from reader.reader import Reader
from extractor.extractor import Extractor
from database.database import Database
from utils.timer import timer

# from models import *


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

    def split_dict(self, d: dict) -> list[dict]:
        """Разделяет результат парсинга на несколько словарей
        для Pydantic-моделей."""

        extractor = Extractor()

        _applicant_keys = ["ФИО", "Телефон", "Email", "Город", "Дата рождения"]
        _resume_keys = ["Вакансия", "Зарплата", "Дополнительная информация"]

        applicant_dict = {k: d.get(k) for k in _applicant_keys}
        resume_dict = {k: d.get(k) for k in _resume_keys}

        education_list = extractor.extract_education_blocks(d.get("Образование"))
        expirience_list = extractor.extract_experience_blocks(d.get("Опыт работы"))
        skill_list = extractor.extract_skills(d.get("Навыки"))

        return applicant_dict, resume_dict, education_list, expirience_list, skill_list

    # def save_to_db(self, cv_bytes: bytes, d: dict):
    #     applicant_dict, resume_dict, education_list, expirience_list, skill_list = (
    #         self.split_dict(d)
    #     )

    #     database = Database(self.config)

    #     applicant = ApplicantSchema(**applicant_dict)
    #     resume = ResumeSchema(**resume_dict)
    #     cv_file = CV_FileSchema(cv_bytes)

    #     database.insert_applicant(applicant)
    #     database.insert_resume(resume)
    #     database.insert_cv_file(cv_file)

    #     for education_block in education_list:
    #         education = EducationSchema(**education_block)
    #         database.insert_education(education)

    #     for expirience_block in expirience_list:
    #         expirience = EducationSchema(**expirience_block)
    #         database.insert_expirience(expirience)

    #     for skill_item in skill_list:
    #         skill = SkillSchema(name=skill_item)
    #         database.insert_skill(skill)

    """Хрень дебильная. Нафик пайдентик"""

    def save_to_db(self, _cv_file: bytes, d: dict):
        applicant_dict, resume_dict, education_list, experience_list, skill_list = (
            self.split_dict(d)
        )

        database = Database(self.config)

        applicant_id = database.insert_applicant(applicant_dict)
        cv_file_id = database.insert_cv_file(_cv_file)
        resume_id = database.insert_resume(applicant_id, cv_file_id, resume_dict)

        for education_block in education_list:
            database.insert_education(resume_id, education_block)

        for experience_block in experience_list:
            database.insert_experience(resume_id, experience_block)

        for skill_item in skill_list:
            database.insert_skill(skill_item)

    @timer
    def parse_docs(self):
        """Обрабатывает все файлы в зависимости от источника
        (локально, через email или Telegram) и сохраняет результаты
        в формате json или в БД.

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

                if self.config.save_regime == "json":
                    filename_wo_ext = os.path.splitext(filename)[0]
                    output_file_name = f"{filename_wo_ext}.json"
                    output_path = os.path.join(self.config.output_dir, output_file_name)
                    self.save_to_json(data_dict, output_path)
                    # logger
                    logger.info(f"Файл обработан. Сохранен в: {output_path}")

                elif self.config.save_regime == "db":
                    self.save_to_db(file_bytes, data_dict)
                    # logger
                    logger.info(f"Файл обработан.")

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

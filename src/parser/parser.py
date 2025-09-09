import os
import json
from typing import Dict, List, NamedTuple, Optional
from loguru import logger

from parser.prettifier import Prettifier
from utils.config import Config
from source.factory import get_source_from_config
from reader.reader import Reader
from extractor.extractor import Extractor
from database.database import Database
from utils.timer import timer


class DB_Entity(NamedTuple):
    """Класс для удобного разделения результата работы
    экстрактора на несколько словарей, соответствующих
    сущностям в БД.

    Даты должны быть в формате DATE."""

    applicant: Dict[str, Optional[str]]
    resume: Dict[str, Optional[str]]
    education_list: List[Dict[str, Optional[str]]]
    experience_list: List[Dict[str, Optional[str]]]
    skill_list: List[Dict[str, Optional[str]]]


class Parser:
    """Класс-оркестратор, управляющий работой других модулей.
    Обеспечивает парсинг файлов и сохранение результатов."""

    def __init__(self, config: Config):  # pragma: no cover
        self.config = config

        self.processed_files = 0
        self.failed_files = 0
        self.failed_filepaths = []
        self.total_files = 0

        # Паттерн "Стратегия"
        if self.config.save_regime == "json":
            self.save = self._save_to_json
        elif self.config.save_regime == "db":
            self.save = self._save_to_db

    def _split_dict(self, data_dict: dict) -> DB_Entity:
        """Разделяет словарь с результатами парсинга на словари,
        содержащие поля конкретных сущностей.
        """
        applicant_fields = ["full_name", "phone", "email", "city", "birthday"]
        resume_fields = ["vacancy", "salary", "additional_info"]

        return DB_Entity(
            applicant={k: data_dict.get(k) for k in applicant_fields},
            resume={k: data_dict.get(k) for k in resume_fields},
            education_list=data_dict.get("education", []),
            experience_list=data_dict.get("experience", []),
            skill_list=data_dict.get("skill", []),
        )

    def _save_to_json(self, filename: str, data_dict: dict, cv_text: str = None):
        """Сохраняет словарь в .json файл.

        Args:
            filename (str): Имя файла.
            data_dict (dict): Данные для сохранения.
            cv_text (str): Текст резюме.
        """

        filename_wo_ext = os.path.splitext(filename)[0]
        output_file_name = f"{filename_wo_ext}.json"
        output_path = os.path.join(self.config.output_dir, output_file_name)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data_dict, f, ensure_ascii=False, indent=4)
            logger.info(f"Файл обработан. Сохранен в: {output_path}")

    def _save_to_db(self, filename: str, data_dict: dict, cv_text: str):
        """Сохранение данных одного резюме в таблицы БД одной транзакцией.

        Args:
            filename (str): Имя файла.
            data_dict (Dict[List]): Результат работы экстрактора.
            cv_text (str): Текст резюме.
        """

        database = Database()
        # Разделение на entity
        db_entity = self._split_dict(data_dict)

        try:
            database.conn.autocommit = False  # ACID: Соблюдаю атомарность транзакций

            applicant = db_entity.applicant
            resume = db_entity.resume
            education_list = db_entity.education_list
            experience_list = db_entity.experience_list
            skill_list = db_entity.skill_list
            cv = {'text': cv_text, 'source': self.config.source_type}

            pretty = Prettifier()  # Унификация дат
            applicant["birthday"] = pretty._prettify_date(applicant["birthday"])

            region_id = database.get_reference_id("region", "name", applicant, "city")
            del applicant["city"]

            applicant_id = database.insert("applicant", applicant, region_id=region_id)
            cv_id = database.insert("cv", cv)
            resume_id = database.insert("resume", resume, applicant_id=applicant_id, cv_id=cv_id)

            for experience in experience_list:
                experience["start_date"] = pretty._prettify_date(
                    experience["start_date"]
                )
                experience["end_date"] = pretty._prettify_date(
                    experience.get("end_date")
                )
                database.insert("experience", experience, resume_id=resume_id)

            for education in education_list:
                education["start_year"] = pretty._prettify_date(
                    education.get("start_year")
                )
                education["end_year"] = pretty._prettify_date(education.get("end_year"))
                database.insert("education", education, resume_id=resume_id)

            for skill in skill_list:

                skill_id = database.get_reference_id("skill", "name", skill, "name")
                if skill_id is None:
                    skill_id = database.insert("skill", skill)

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

        # Выбор источника данных
        source = get_source_from_config(self.config)  # pragma: no cover

        for filename, file_bytes in source.get_files_from_source():

            try:
                cv_text = reader.read_file(
                    filename, file_bytes
                )  # Читаем житие (CV, или Curriculum Vitae)

                data_dict = extractor.build_data_dict(cv_text)

                # Инкапсулирую метод сохранения через стратегию
                self.save(filename=filename, data_dict=data_dict, cv_text=cv_text)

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

from datetime import date
from loguru import logger
import psycopg

from utils.config import Config
from utils.singleton import Singleton

# from models import *


class Database(metaclass=Singleton):
    def __init__(self, config: Config) -> None:
        self.config = config
        if "conn" not in self.__dict__:
            if self.validate_config():
                self.database = self.config.db_name
                self.host = self.config.db_host
                self.user = self.config.db_user
                self.password = self.config.db_password
                self.port = self.config.db_port

                self.conn = self.connect()
            else:
                raise AttributeError("БД не инициализирована!")

    def validate_config(self):
        """Проверка инициализации БД."""
        if all(
            (
                self.config.db_name,
                self.config.db_host,
                self.config.db_user,
                self.config.db_password,
                self.config.db_port,
            )
        ):
            return True
        else:
            return False

    def connect(self):
        return psycopg.connect(
            dbname=self.database,
            host=self.host,
            user=self.user,
            password=self.password,
            port=self.port,
        )

    # ======================================================================================================================

    def insert_applicant(self, applicant: dict):
        try:
            insert = "INSERT INTO applicant (full_name, phone, email, city, birthday) VALUES (%s, %s, %s, %s, %s) RETURNING id;"
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (
                        applicant.get("ФИО"),
                        applicant.get("Телефон"),
                        applicant.get("Email"),
                        applicant.get("Город"),
                        applicant.get("Дата рождения"),
                    ),
                )
                applicant_id = cur.fetchone()[0]
            self.conn.commit()

            return applicant_id

        except Exception as e:
            print(e)
            logger.error("АЛЁ, ОТКАТ!")
            self.conn.rollback()

    def insert_resume(self, applicant_id, cv_file_id, resume: dict):
        try:
            insert = "INSERT INTO resume (vacancy, salary, additional_info, applicant_id, cv_file_id) VALUES (%s, %s, %s, %s, %s) RETURNING id;"
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (
                        resume.get("Вакансия"),
                        resume.get("Зарплата"),
                        resume.get("Дополнительная информация"),
                        applicant_id,
                        cv_file_id,
                    ),
                )
                resume_id = cur.fetchone()[0]
            self.conn.commit()

            return resume_id

        except Exception as e:
            print(e)
            self.conn.rollback()

    def insert_education(self, resume_id, education: dict):
        try:
            insert = "INSERT INTO education (institution, major, level, start_year, end_year, resume_id) VALUES (%s, %s, %s, %s, %s, %s)"
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (
                        education.get("institution"),
                        education.get("major"),
                        education.get("level"),
                        education.get("start_year"),
                        education.get("end_year"),
                        resume_id,
                    ),
                )
            self.conn.commit()

        except Exception as e:
            print(e)
            self.conn.rollback()

    def insert_experience(self, resume_id, expirience: dict):
        try:
            insert = "INSERT INTO expirience (company, position, start_date, end_date, resume_id) VALUES (%s, %s, %s, %s, %s)"
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (
                        expirience.get("company"),
                        expirience.get("position"),
                        expirience.get("start_date"),
                        expirience.get("end_date"),
                        resume_id,
                    ),
                )
            self.conn.commit()

        except Exception as e:
            print(e)
            self.conn.rollback()

    def insert_skill(self, name: str):
        try:
            insert = "INSERT INTO skill (name) VALUES (%s) RETURNING id;"
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (name,),
                )
            self.conn.commit()

        except Exception as e:
            print(e)
            self.conn.rollback()

    def insert_cv_file(self, _cv_file: bytes):
        try:
            insert = 'INSERT INTO cv_file ("binary") VALUES (%s) RETURNING id;'
            with self.conn.cursor() as cur:
                cur.execute(
                    insert,
                    (_cv_file,),
                )
            cv_file_id = cur.fetchone()[0]
            self.conn.commit()

            return cv_file_id

        except Exception as e:
            print(e)
            self.conn.rollback()


if __name__ == "__main__":
    db = Database(
        database="tstbase",
        host="localhost",
        user="postgres",
        password="pgpwd",
        port=5432,
    )

    db.insert_t1("aaaaa", {"p1": date(2001, 2, 1), "p2": date(2010, 5, 1)})

    data = db.select_t1()

    for i_t1, (t1, t1_detail) in enumerate(data.items(), start=1):
        print(f"{i_t1=} - {t1=}")
        for i_d, detail in enumerate(t1_detail, start=1):
            print(f"\t{i_d} - {detail=}")

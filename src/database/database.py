from datetime import date
from typing import Optional
from loguru import logger
import psycopg

from utils.config import Config
from utils.singleton import Singleton

# from models import *


class Database(metaclass=Singleton):
    def __init__(self) -> None:

        self.config = Config()

        if "conn" not in self.__dict__:
            self.db_name = self.config.db_name
            self.host = self.config.db_host
            self.user = self.config.db_user
            self.password = self.config.db_password
            self.port = self.config.db_port

            self.conn = self.connect()
            self.cur = self.conn.cursor()

    def connect(self):
        try:
            return psycopg.connect(
                dbname=self.db_name,
                host=self.host,
                user=self.user,
                password=self.password,
                port=self.port,
            )
        except Exception as e:
            logger.error(f"Ошибка подключения к БД: {e}")
            raise

    def disconnect(self):
        self.cur.close()
        self.conn.close()

    # ======================================================================================================================

    def insert(self, table: str, data: dict, **foreign_keys: Optional[dict[str, str]]):
        """Вставляет одну запись в таблицу."""

        columns = list(data.keys()) + list(foreign_keys.keys())
        placeholders = ",".join(["%s"] * len(columns))
        columns = ",".join(columns)
        values = list(data.values()) + list(foreign_keys.values())
        values = [v if v != "" else None for v in values]
        values = tuple(values)

        sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders}) RETURNING id;"

        try:
            self.cur.execute(sql, values)
            inserted_id = self.cur.fetchone()[0]
            return inserted_id

        except Exception as e:
            logger.error(f"Ошибка при добавлении в БД: {e}")
            raise

    def clear_table(self, table: str):
        try:
            self.cur.execute(f"DELETE FROM {table}")
            logger.info(f"Таблица {table} очищена")

        except Exception as e:
            logger.error(f"Ошибка при очистке таблицы {table}: {e}")
            raise

    def _delete_everything(self):
        """
        Метод для дебагинга, удаляет все данные из всех таблиц
        """
        self.cur.execute("DELETE FROM experience")
        self.cur.execute("DELETE FROM education")
        self.cur.execute("DELETE FROM resume_to_skill")
        self.cur.execute("DELETE FROM skill")
        self.cur.execute("DELETE FROM resume")
        self.cur.execute("DELETE FROM applicant")
        self.conn.commit()

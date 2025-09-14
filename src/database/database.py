from typing import Optional
from loguru import logger
import psycopg

from utils.config import Config
from utils.singleton import Singleton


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
        """Вставляет одну запись в таблицу.

        Args:
            table (str): Название таблицы БД.
            data (dict): Словарь, соответствующий данной сущности.
            foreign_keys: Опциональные аргументы, соответствующие первичным ключам таблиц.
        """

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

    def get_reference_id(
        self,
        table_name: str,
        field_name: str,
        instance: dict[str, Optional[str]],
        search_field: Optional[str],
    ) -> int:
        """
        Функция для работы со справочниками.
        Не допускает дублирование записей.

        Args:
            table_name (str): Имя таблицы БД, по которой производится поиск.
            field_name (str): Имя поля, по которому производится поиск в данной таблице.
            instance (dict): Словарь, данные из которого используется для поиска.
            search_value (str): Имя поля, значение которого необходимо найти.

            По умолчанию поиск проводится по той же таблице.

        Returns:
            reference_id (int): id записи в таблице.
        """

        sql = f"SELECT id FROM {table_name} WHERE {field_name} = %s"
        self.cur.execute(sql, (instance.get(search_field),))
        row = self.cur.fetchone()
        if row:
            return row[0]
        else:
            return None

    def _clear_table(self, table: str):  # pragma: no cover
        """
        Метод для дебагинга, удаляет все данные из таблицы.
        """
        try:
            self.cur.execute(f"DELETE FROM {table}")
            self.conn.commit()
            logger.info(f"Таблица {table} очищена")

        except Exception as e:
            logger.error(f"Ошибка при очистке таблицы {table}: {e}")
            raise

    def _delete_everything(self):  # pragma: no cover
        """
        Метод для дебагинга, удаляет все данные из всех таблиц и обновляет индексы.
        """

        self.cur.execute(
            "TRUNCATE TABLE applicant, education, experience, resume, resume_to_skill, skill, cv RESTART IDENTITY CASCADE;"
        )
        self.conn.commit()

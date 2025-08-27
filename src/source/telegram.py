from telethon.sync import TelegramClient, events
from typing import Iterable, Tuple

from source.base import BaseSource
from loguru import logger

from utils.config import Config


class TelegramSource(BaseSource):
    """Класс для работы с Telegram."""

    def __init__(self, config: Config):  # pragma: no cover
        super().__init__(config)
        self.session = self.config.tg_session_name
        self.api_id = self.config.tg_api_id
        self.api_hash = self.config.tg_api_hash
        self.tg_target = self.config.tg_target
        self.tg_phone = self.config.tg_phone

    def connect_to_telegram(self):
        """Подключение к Telegram."""
        client = TelegramClient(
            session=self.session, api_id=self.api_id, api_hash=self.api_hash
        )
        return client

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:

        with self.connect_to_telegram() as client:
            logger.success(f"Подключение к {self.tg_target} установлено.")
            try:
                for message in client.get_messages(self.tg_target):
                    file = message.file

                    if file and self._ext_is_supported(message.file.name):
                        yield from self.handler(
                            file.name, lambda: client.download_media(message, bytes)
                        )

            except Exception as e:
                logger.error(f"Ошибка Telegram: {e}")

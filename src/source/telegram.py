from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument
from io import BytesIO
import asyncio
from typing import Iterable, Tuple

from source.base import BaseSource
from loguru import logger


class TelegramSource(BaseSource):
    """Класс для работы с Telegram."""

    def __init__(self, config):
        super().__init__(config)
        self.config = config

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:
        async def async_fetch():
            client = TelegramClient(
                self.config.tg_session_name,
                self.config.tg_api_id,
                self.config.tg_api_hash,
            )
            await client.start()
            logger.info("Подключение к Telegram")
            target = self.config.tg_target

            results = []

            async for message in client.iter_messages(target):
                if message.media and isinstance(message.media, MessageMediaDocument):
                    document = message.media.document
                    filename = (
                        document.attributes[0].file_name
                        if document.attributes
                        else "unknown"
                    )
                    bio = BytesIO()
                    await client.download_media(message, file=bio)
                    bio.seek(0)
                    file_bytes = bio.read()

                    result = self.fetch_binary_safe(filename, lambda: file_bytes)
                    if result is not None:
                        results.append(result)

            await client.disconnect()
            return results

        files = asyncio.run(async_fetch())
        for file in files:
            yield file

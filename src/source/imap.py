import email
import imaplib
import time
from imap_tools import MailBox
from typing import Iterable, Tuple

from loguru import logger

from source.base import BaseSource
from utils.config import Config


class IMAPSource(BaseSource):
    """Класс, отвечающий за работу с вложениями писем на электронной почте."""

    def __init__(self, config: Config):
        super().__init__(config)
        self.host = self.config.mail_host
        self.username = self.config.mail_username
        self.password = self.config.mail_password
        self.folder = self.config.mail_folder

    def connect(self):
        """Подключение к почте via IMAP."""
        mailbox = MailBox(self.host)
        mailbox.login(self.username, self.password, self.folder)
        return mailbox

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:

        try:

            with self.connect() as mb:
                logger.success(f"Подключение к {self.username} через IMAP установлено.")

                for msg in mb.fetch():
                    for att in msg.attachments:

                        if self._ext_is_supported(att.filename):
                            yield from self.handler(att.filename, lambda: att.payload)

        except Exception as e:
            logger.error(f"Ошибка IMAP: {e}")

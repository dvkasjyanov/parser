from imap_tools import MailBox
from typing import Iterable, Tuple

from loguru import logger

from source.base import BaseSource


class IMAPSource(BaseSource):
    """Класс, отвечающий за работу с вложениями писем на электронной почте."""

    def connect(self):
        """Подключение к почте via IMAP."""
        mailbox = MailBox(self.config.mail_host)
        mailbox.login(self.config.mail_username, self.config.mail_password, "Inbox")
        return mailbox

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:

        try:
            with self.connect() as mb:
                logger.success(
                    f"Подключение к {self.config.mail_username} через IMAP установлено."
                )
                for msg in mb.fetch():
                    for att in msg.attachments:
                        result = self.fetch_binary_safe(
                            att.filename, lambda: att.payload
                        )
                        if result is not None:
                            yield result  # get_files_from_source - генератор

        except Exception as e:
            logger.error(f"Ошибка IMAP: {e}")

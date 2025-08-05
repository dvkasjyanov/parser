from imap_tools import MailBox
from typing import Iterable, Tuple

from loguru import logger

from source.base import BaseSource
from utils.config import Config


class IMAPSource(BaseSource):    
    """Класс, отвечающий за работу с вложениями писем на электронной почте."""

    def __init__(self, config: Config):
        self.config = config

    def connect(self):
        '''Подключение к почте via IMAP.'''
        mailbox = MailBox(self.config.mail_host)
        mailbox.login(self.config.mail_username, self.config.mail_password, "Inbox")
        return mailbox

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:

        try:
            with self.connect() as mb:
                logger.success(f"Подключение к {self.config.mail_username} через IMAP установлено.")
                for msg in mb.fetch():
                    for att in msg.attachments:
                        result = self.read_file_safe(att.filename, lambda: att.payload)
                        if result is not None:
                            yield result  # get_files - генератор 

        except Exception as e:
            logger.error(f"Ошибка IMAP: {e}")

# TODO: Конкретизировать исключения                            
# except imaplib.IMAP4.error:
#     logger.error("Неверные логин или пароль.")
# except socket.gaierror:
#     logger.error("Ошибка сети или неправильный адрес IMAP-сервера.")
# except ssl.SSLError:
#     logger.error("Проблема с SSL-соединением.")
# except Exception as e:
#     logger.error(f"Другая ошибка: {e}")
import imaplib
import socket
import ssl
from imap_tools import MailBox
from typing import Iterable, Tuple

from loguru import logger

from source.base import BaseSource
from utils.config import Config


class IMAPSource(BaseSource):    
    def __init__(self):
        config = Config()
        self.mail_username = config.mail_username
        self.mail_password = config.mail_password

    def get_files(self) -> Iterable[Tuple[str, bytes]]:

        # try:
        with MailBox('imap.gmail.com').login(self.mail_username, self.mail_password, "Inbox") as mb:
            logger.success(f"Подключение к {self.mail_username} через IMAP установлено.")
            for msg in mb.fetch():
                for att in msg.attachments:
                    if att.filename.endswith(('.docx', '.pdf')):
                        yield att.filename, att.payload  # get_files - генератор

        # TODO: Допилить исключения                            
        # except imaplib.IMAP4.error:
        #     logger.error("Неверные логин или пароль.")
        # except socket.gaierror:
        #     logger.error("Ошибка сети или неправильный адрес IMAP-сервера.")
        # except ssl.SSLError:
        #     logger.error("Проблема с SSL-соединением.")
        # except Exception as e:
        #     logger.error(f"Другая ошибка: {e}")
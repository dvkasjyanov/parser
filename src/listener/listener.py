import threading
import time
import queue
from typing import Tuple

from source.imap import IMAPSource
from source.telegram import TelegramSource
from utils.config import Config


config = Config()

file_queue: queue.Queue[Tuple[str, bytes]] = queue.Queue()  # Очередь для новых файлов


# --- Поток для IMAP ---
def run_imap(self):
    imap = IMAPSource(config)
    for filename, content in imap.listen():
        file_queue.put(("email", filename, content))


# --- Поток для Telegram ---
def run_telegram(self):
    tg = TelegramSource(config)
    for filename, content in tg.listen():
        file_queue.put(("telegram", filename, content))


# --- Основной поток ---
def listen():
    threading.Thread(target=run_imap, daemon=True).start()
    threading.Thread(target=run_telegram, daemon=True).start()

    while True:
        # Обработка новых файлов
        while not file_queue.empty():
            source, filename, content = file_queue.get()
            print(f"Новый файл из {source}: {filename}")

        # Статус раз в 10 секунд
        print("Прослушивание...")
        time.sleep(10)

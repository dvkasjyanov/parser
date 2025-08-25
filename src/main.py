import os
from pprint import pprint  # pragma: no cover
from utils.config import Config

from parser.parser import Parser
from utils.logger import create_logger


if __name__ == "__main__":

    config = Config()

    logger = create_logger(
        logfile_name=config.log_file, level=config.log_level, format=config.log_format
    )

    # def clear_output_dir():  # pragma: no cover
    #     """Очистка папки (для удобства и наглядности)"""
    #     for f in os.listdir(config.output_dir):
    #         os.remove(os.path.join(config.output_dir, f))

    # clear_output_dir()

    parser = Parser(config)
    parser.parse_docs()

    # data = (
    #     {
    #         "birthday": "",
    #         "city": "Ростов-на-Дону",
    #         "email": "katya.marketing@example.com",
    #         "full_name": "Екатерина Миронова",
    #         "phone": "+7 (926) 543-21-00",
    #     },
    #     {
    #         "additional_info": "О себе \n Умею анализировать рынок и запускать эффективные рекламные кампании. \nИнтересуюсь цифровыми трендами",
    #         "salary": "",
    #         "vacancy": "Маркетолог",
    #     },
    #     [
    #         {
    #             "institution": "ЮФУ",
    #             "level": "",
    #             "major": "",
    #             "start_year": 2020,
    #             "end_year": 2024,
    #         }
    #     ],
    #     [
    #         {
    #             "company": "Альфа-Маркет",
    #             "position": "Маркетолог",
    #             "start_date": "01-01-2020",
    #             "end_date": "01-01-2024",
    #         },
    #     ],
    #     [
    #         "Digital-маркетинг",
    #         "Контекстная реклама, SMM",
    #         "Аналитика (Google Analytics, Яндекс.Метрика)",
    #     ],
    # )

    # parser.save_to_db(data)

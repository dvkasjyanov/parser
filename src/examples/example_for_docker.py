from time import sleep
from utils.logger import create_logger

from dotenv import load_dotenv

# pragma: no cover
def main():
    logger = create_logger()
    while True:
        logger.info("Привет от Питона!")
        sleep(10)


# pragma: no cover
if __name__ == "__main__":
    load_dotenv()
    main()

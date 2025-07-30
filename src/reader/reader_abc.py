from abc import ABC, abstractmethod


class Reader(ABC):

    @abstractmethod
    def read(filename: str) -> str:
        pass

    def prettifie(self, text: str) -> str:
        text = text.replace("*", "").replace('\xa0', ' ')
        return text
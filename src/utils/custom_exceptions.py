class UnsupportedFileTypeError(Exception):  # pragma: no cover
    def __init__(self, path: str, ext: str):
        self.path = path
        self.ext = ext
        super().__init__(f"Неподдерживаемый формат файла: {self.ext} ({self.path})")
class DomainError(Exception):
    pass


class InvalidFileFormatError(DomainError):
    def __init__(self, content_type: str | None):
        self.content_type = content_type or "Неизвестная ошибка"
        super().__init__(f"Неподдерживаемый формат файла: {self.content_type}")

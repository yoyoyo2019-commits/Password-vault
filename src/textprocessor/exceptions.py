"""Исключения проекта."""


class TextProcessorError(Exception):
    """Базовое исключение."""


class FileAccessError(TextProcessorError):
    """Файл недоступен, не найден или нет прав."""


class TextDecodeError(TextProcessorError):
    """Не удалось декодировать файл."""


class InvalidPatternError(TextProcessorError):
    """Некорректный шаблон поиска."""


class ConversionError(TextProcessorError):
    """Ошибка конвертации кодировки."""


class UnknownEncodingError(ConversionError):
    """Неизвестное имя кодировки."""

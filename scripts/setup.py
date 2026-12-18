"""Вспомогательный скрипт: проверяет окружение разработчика."""
import sys


def main() -> int:
    if sys.version_info < (3, 9):
        print("Нужен Python 3.9+")
        return 1
    print("Окружение подходит. Установка: pip install -e .[dev]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

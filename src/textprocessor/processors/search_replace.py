"""Поиск и замена в тексте."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Tuple

from ..exceptions import InvalidPatternError


@dataclass(frozen=True)
class Match:
    line: int      # номер строки, с 1
    column: int    # позиция в строке, с 1
    text: str      # содержимое строки


class SearchReplaceProcessor:
    def __init__(
        self,
        pattern: str,
        replacement: str = "",
        regex: bool = False,
        ignore_case: bool = False,
    ) -> None:
        if not pattern:
            raise InvalidPatternError("Шаблон поиска не может быть пустым")
        flags = re.IGNORECASE if ignore_case else 0
        try:
            self._re = re.compile(pattern if regex else re.escape(pattern), flags)
        except re.error as exc:
            raise InvalidPatternError(f"Некорректное выражение: {exc}") from exc
        self._replacement = replacement
        self._regex = regex

    def search(self, text: str) -> List[Match]:
        result: List[Match] = []
        for number, line in enumerate(text.splitlines(), start=1):
            for m in self._re.finditer(line):
                result.append(Match(number, m.start() + 1, line))
        return result

    def replace(self, text: str) -> Tuple[str, int]:
        repl = self._replacement if self._regex else self._replacement.replace("\\", "\\\\")
        try:
            return self._re.subn(repl, text)
        except re.error as exc:
            raise InvalidPatternError(f"Некорректная строка замены: {exc}") from exc

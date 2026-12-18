"""Форматирование текста."""
from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass
from typing import Optional


@dataclass
class FormatOptions:
    width: Optional[int] = None      # перенос строк; None — не переносить
    strip_trailing: bool = True      # убрать пробелы в конце строк
    max_blank_lines: int = 1         # максимум подряд идущих пустых строк
    eol: str = "lf"                  # "lf" или "crlf"


class TextFormatter:
    def __init__(self, options: Optional[FormatOptions] = None) -> None:
        self.options = options or FormatOptions()
        if self.options.eol not in ("lf", "crlf"):
            raise ValueError("eol должен быть 'lf' или 'crlf'")
        if self.options.width is not None and self.options.width < 1:
            raise ValueError("width должен быть положительным")
        if self.options.max_blank_lines < 0:
            raise ValueError("max_blank_lines не может быть отрицательным")

    def format(self, text: str) -> str:
        o = self.options
        lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        if o.strip_trailing:
            lines = [ln.rstrip() for ln in lines]
        if o.width:
            wrapped = []
            for ln in lines:
                wrapped.extend(textwrap.wrap(ln, o.width) or [""])
            lines = wrapped
        out, blanks = [], 0
        for ln in lines:
            blanks = blanks + 1 if ln == "" else 0
            if blanks <= o.max_blank_lines:
                out.append(ln)
        result = "\n".join(out)
        if o.eol == "crlf":
            result = result.replace("\n", "\r\n")
        return result

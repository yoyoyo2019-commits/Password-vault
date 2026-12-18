"""Конвертация кодировок."""
from __future__ import annotations

import codecs
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Union

from ..exceptions import ConversionError, UnknownEncodingError
from ..file_manager import FileManager

PathLike = Union[str, Path]


@dataclass(frozen=True)
class ConversionResult:
    src: Path
    dst: Path
    source_encoding: str
    target_encoding: str
    chars: int


class EncodingConverter:
    def __init__(
        self,
        target: str = "utf-8",
        source: Optional[str] = None,
        errors: str = "strict",
        file_manager: Optional[FileManager] = None,
    ) -> None:
        for name in filter(None, (target, source)):
            try:
                codecs.lookup(name)
            except LookupError as exc:
                raise UnknownEncodingError(f"Неизвестная кодировка: {name}") from exc
        if errors not in ("strict", "replace"):
            raise ValueError("errors должен быть 'strict' или 'replace'")
        self.target, self.source, self.errors = target, source, errors
        self.fm = file_manager or FileManager()

    def convert_file(self, src: PathLike, dst: Optional[PathLike] = None) -> ConversionResult:
        text, src_enc = self.fm.read_text(src, self.source)
        try:
            text.encode(self.target, errors=self.errors)
        except UnicodeEncodeError as exc:
            raise ConversionError(
                f"{src}: символ не представим в {self.target}: {exc}"
            ) from exc
        destination = Path(dst) if dst else Path(src)
        in_place = destination == Path(src)
        if self.errors == "replace":
            text = text.encode(self.target, errors="replace").decode(self.target)
        self.fm.write_text(destination, text, self.target, backup=in_place)
        return ConversionResult(Path(src), destination, src_enc, self.target, len(text))

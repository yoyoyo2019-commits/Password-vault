"""Файловый менеджер: поиск файлов, чтение/запись текста."""
from __future__ import annotations

import codecs
import shutil
from pathlib import Path
from typing import List, Optional, Tuple, Union

from ..exceptions import FileAccessError, TextDecodeError

PathLike = Union[str, Path]

_BOMS = [
    (codecs.BOM_UTF8, "utf-8-sig"),
    (codecs.BOM_UTF16_LE, "utf-16"),
    (codecs.BOM_UTF16_BE, "utf-16"),
]


class FileManager:
    """Единая точка доступа к файловой системе."""

    def __init__(self, fallback_encoding: str = "cp1251") -> None:
        self.fallback_encoding = fallback_encoding

    def collect_files(
        self, path: PathLike, pattern: str = "*.txt", recursive: bool = True
    ) -> List[Path]:
        p = Path(path)
        if not p.exists():
            raise FileAccessError(f"Путь не найден: {p}")
        if p.is_file():
            return [p]
        found = p.rglob(pattern) if recursive else p.glob(pattern)
        return sorted(f for f in found if f.is_file())

    def detect_encoding(self, path: PathLike) -> str:
        data = self._read_bytes(path)
        for bom, name in _BOMS:
            if data.startswith(bom):
                return name
        try:
            data.decode("utf-8")
            return "utf-8"
        except UnicodeDecodeError:
            return self.fallback_encoding

    def read_text(
        self, path: PathLike, encoding: Optional[str] = None
    ) -> Tuple[str, str]:
        enc = encoding or self.detect_encoding(path)
        data = self._read_bytes(path)
        try:
            return data.decode(enc), enc
        except (UnicodeDecodeError, LookupError) as exc:
            raise TextDecodeError(f"Не удалось прочитать {path} как {enc}: {exc}") from exc

    def write_text(
        self,
        path: PathLike,
        text: str,
        encoding: str = "utf-8",
        backup: bool = False,
    ) -> Path:
        p = Path(path)
        try:
            if backup and p.exists():
                shutil.copy2(p, p.with_name(p.name + ".bak"))
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "w", encoding=encoding, newline="") as fh:
                fh.write(text)
        except (OSError, LookupError) as exc:
            raise FileAccessError(f"Не удалось записать {p}: {exc}") from exc
        return p

    @staticmethod
    def _read_bytes(path: PathLike) -> bytes:
        try:
            return Path(path).read_bytes()
        except OSError as exc:
            raise FileAccessError(f"Не удалось прочитать {path}: {exc}") from exc

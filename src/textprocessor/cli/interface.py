"""Интерфейс командной строки."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from ..converters import EncodingConverter
from ..exceptions import TextProcessorError
from ..file_manager import FileManager
from ..processors import FormatOptions, SearchReplaceProcessor, TextFormatter


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="textprocessor", description="Обработка текстовых файлов")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_path(p: argparse.ArgumentParser) -> None:
        p.add_argument("path", help="файл или каталог")
        p.add_argument("--glob", default="*.txt", help="маска файлов (по умолчанию *.txt)")

    s = sub.add_parser("search", help="поиск")
    s.add_argument("pattern")
    add_path(s)
    s.add_argument("--regex", action="store_true")
    s.add_argument("-i", "--ignore-case", action="store_true")

    r = sub.add_parser("replace", help="замена")
    r.add_argument("pattern")
    r.add_argument("replacement")
    add_path(r)
    r.add_argument("--regex", action="store_true")
    r.add_argument("-i", "--ignore-case", action="store_true")
    r.add_argument("--dry-run", action="store_true")
    r.add_argument("--no-backup", action="store_true")

    f = sub.add_parser("format", help="форматирование")
    add_path(f)
    f.add_argument("--width", type=int)
    f.add_argument("--eol", choices=["lf", "crlf"], default="lf")

    c = sub.add_parser("convert", help="конвертация кодировки")
    add_path(c)
    c.add_argument("--to", dest="target", default="utf-8")
    c.add_argument("--from", dest="source")
    c.add_argument("--out", help="каталог для результата (по умолчанию — перезапись)")
    return parser


def _run(args: argparse.Namespace) -> None:
    fm = FileManager()
    files = fm.collect_files(args.path, args.glob)

    if args.command == "search":
        proc = SearchReplaceProcessor(args.pattern, regex=args.regex, ignore_case=args.ignore_case)
        for file in files:
            text, _ = fm.read_text(file)
            for m in proc.search(text):
                print(f"{file}:{m.line}:{m.column}: {m.text}")

    elif args.command == "replace":
        proc = SearchReplaceProcessor(
            args.pattern, args.replacement, regex=args.regex, ignore_case=args.ignore_case
        )
        for file in files:
            text, enc = fm.read_text(file)
            new_text, count = proc.replace(text)
            if count and not args.dry_run:
                fm.write_text(file, new_text, enc, backup=not args.no_backup)
            print(f"{file}: замен {count}" + (" (dry-run)" if args.dry_run else ""))

    elif args.command == "format":
        fmt = TextFormatter(FormatOptions(width=args.width, eol=args.eol))
        for file in files:
            text, enc = fm.read_text(file)
            fm.write_text(file, fmt.format(text), enc)
            print(f"{file}: отформатирован")

    elif args.command == "convert":
        conv = EncodingConverter(target=args.target, source=args.source, file_manager=fm)
        for file in files:
            dst = Path(args.out) / file.name if args.out else None
            res = conv.convert_file(file, dst)
            print(f"{res.src}: {res.source_encoding} -> {res.target_encoding}")


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        _run(args)
    except TextProcessorError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

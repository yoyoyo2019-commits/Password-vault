# Публичный API

```python
from textprocessor.file_manager import FileManager
from textprocessor.processors import SearchReplaceProcessor, TextFormatter, FormatOptions
from textprocessor.converters import EncodingConverter
```

| Объект | Метод | Описание |
|---|---|---|
| `FileManager` | `collect_files(path, pattern="*.txt", recursive=True)` | список файлов |
| | `detect_encoding(path)` | определение кодировки |
| | `read_text(path, encoding=None)` | чтение; возвращает `(text, encoding)` |
| | `write_text(path, text, encoding="utf-8", backup=False)` | запись, опционально `.bak` |
| `SearchReplaceProcessor(pattern, replacement="", regex=False, ignore_case=False)` | `search(text)` | список `Match` |
| | `replace(text)` | `(новый_текст, число_замен)` |
| `TextFormatter(options)` | `format(text)` | отформатированный текст |
| `EncodingConverter(target="utf-8", source=None)` | `convert_file(src, dst=None)` | `ConversionResult` |

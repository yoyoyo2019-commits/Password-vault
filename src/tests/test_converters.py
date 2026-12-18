import pytest

from textprocessor.converters import EncodingConverter
from textprocessor.exceptions import ConversionError, UnknownEncodingError


def test_cp1251_to_utf8(tmp_path):
    src = tmp_path / "a.txt"
    src.write_bytes("привет".encode("cp1251"))
    dst = tmp_path / "out" / "a.txt"
    res = EncodingConverter("utf-8").convert_file(src, dst)
    assert dst.read_text(encoding="utf-8") == "привет"
    assert res.source_encoding == "cp1251"


def test_unrepresentable(tmp_path):
    src = tmp_path / "a.txt"
    src.write_text("привет", encoding="utf-8")
    with pytest.raises(ConversionError):
        EncodingConverter("ascii").convert_file(src, tmp_path / "b.txt")


def test_unknown_encoding():
    with pytest.raises(UnknownEncodingError):
        EncodingConverter("no-such-enc")

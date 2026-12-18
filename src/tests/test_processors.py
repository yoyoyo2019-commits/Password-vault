import pytest

from textprocessor.exceptions import InvalidPatternError
from textprocessor.processors import FormatOptions, SearchReplaceProcessor, TextFormatter


def test_search_positions():
    res = SearchReplaceProcessor("foo").search("a foo\nbar\nfoo foo")
    assert [(m.line, m.column) for m in res] == [(1, 3), (3, 1), (3, 5)]


def test_replace_plain_and_regex():
    assert SearchReplaceProcessor("a.b", "X").replace("a.b axb") == ("X axb", 1)
    assert SearchReplaceProcessor(r"a.b", "X", regex=True).replace("a.b axb") == ("X X", 2)


def test_ignore_case():
    assert SearchReplaceProcessor("hello", "bye", ignore_case=True).replace("Hello HELLO")[1] == 2


def test_invalid_pattern():
    with pytest.raises(InvalidPatternError):
        SearchReplaceProcessor("(", regex=True)
    with pytest.raises(InvalidPatternError):
        SearchReplaceProcessor("")


def test_format_basic():
    text = "a  \r\n\n\n\n b\t"
    assert TextFormatter().format(text) == "a\n\n b"


def test_format_width_and_crlf():
    out = TextFormatter(FormatOptions(width=5, eol="crlf")).format("aaa bbb ccc")
    assert out == "aaa\r\nbbb\r\nccc"


def test_format_bad_options():
    with pytest.raises(ValueError):
        TextFormatter(FormatOptions(eol="cr"))

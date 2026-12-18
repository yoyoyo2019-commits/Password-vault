import pytest

from textprocessor.exceptions import FileAccessError
from textprocessor.file_manager import FileManager


def test_collect_files(tmp_path):
    (tmp_path / "a.txt").write_text("x")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.txt").write_text("y")
    (tmp_path / "c.md").write_text("z")
    names = [p.name for p in FileManager().collect_files(tmp_path)]
    assert names == ["a.txt", "b.txt"]


def test_detect_and_read_cp1251(tmp_path):
    f = tmp_path / "a.txt"
    f.write_bytes("привет".encode("cp1251"))
    text, enc = FileManager().read_text(f)
    assert (text, enc) == ("привет", "cp1251")


def test_write_backup(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("old", encoding="utf-8")
    FileManager().write_text(f, "new", backup=True)
    assert (tmp_path / "a.txt.bak").read_text() == "old"
    assert f.read_text() == "new"


def test_missing_path():
    with pytest.raises(FileAccessError):
        FileManager().collect_files("/no/such/path")

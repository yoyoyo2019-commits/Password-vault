from textprocessor.cli import main


def test_search(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("hello\nworld\n")
    assert main(["search", "world", str(tmp_path)]) == 0
    assert "a.txt:2:1" in capsys.readouterr().out


def test_replace_dry_run_and_real(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("foo foo")
    main(["replace", "foo", "bar", str(f), "--dry-run"])
    assert f.read_text() == "foo foo"
    main(["replace", "foo", "bar", str(f)])
    assert f.read_text() == "bar bar"
    assert (tmp_path / "a.txt.bak").exists()


def test_error_code(capsys):
    assert main(["search", "x", "/no/such/dir"]) == 1
    assert "Ошибка" in capsys.readouterr().err

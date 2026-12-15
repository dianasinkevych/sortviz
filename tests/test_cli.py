import pytest

from sortviz.cli import main


def test_cli_creates_gif(tmp_path):
    out = tmp_path / "out.gif"
    main(["--algorithm", "bubble", "--array", "3", "1", "2", "--output", str(out)])
    assert out.exists() and out.stat().st_size > 0


@pytest.mark.parametrize(
    "algorithm",
    ["bubble", "insertion", "selection", "merge", "quick", "heap", "shell", "counting"],
)
def test_cli_every_algorithm(tmp_path, algorithm):
    out = tmp_path / f"{algorithm}.gif"
    main(["--algorithm", algorithm, "--array", "4", "1", "3", "2", "--output", str(out)])
    assert out.exists()


def test_cli_reads_sys_argv(tmp_path, monkeypatch):
    import sys
    out = tmp_path / "argv.gif"
    monkeypatch.setattr(sys, "argv", ["sortviz", "--array", "2", "1", "--output", str(out)])
    main()
    assert out.exists()


def test_cli_prints_summary(tmp_path, capsys):
    out = tmp_path / "out.gif"
    main(["--array", "2", "1", "--output", str(out)])
    assert "Input array: [2, 1]" in capsys.readouterr().out


def test_cli_rejects_negative(tmp_path):
    with pytest.raises(SystemExit):
        main(["--array", "3", "-1", "2", "--output", str(tmp_path / "x.gif")])


def test_cli_rejects_non_integer(tmp_path):
    with pytest.raises(SystemExit):
        main(["--array", "3", "1.5", "--output", str(tmp_path / "x.gif")])


def test_cli_rejects_unknown_algorithm(tmp_path):
    with pytest.raises(SystemExit):
        main(["--algorithm", "nope", "--output", str(tmp_path / "x.gif")])


def test_cli_rejects_non_gif_output(tmp_path):
    with pytest.raises(SystemExit):
        main(["--array", "2", "1", "--output", str(tmp_path / "x.png")])
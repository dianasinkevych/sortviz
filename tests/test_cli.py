import sys

import pytest

from sortviz.cli import main


def test_cli_creates_gif(tmp_path, monkeypatch):
    out = tmp_path / "out.gif"
    monkeypatch.setattr(
        sys, "argv",
        ["sortviz", "--algorithm", "bubble", "--array", "3", "1", "2", "--output", str(out)],
    )
    main()
    assert out.exists() and out.stat().st_size > 0


def test_cli_rejects_negative(tmp_path, monkeypatch):
    monkeypatch.setattr(
        sys, "argv",
        ["sortviz", "--array", "3", "-1", "2", "--output", str(tmp_path / "x.gif")],
    )
    with pytest.raises(SystemExit):
        main()
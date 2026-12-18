"""The shipped package names no internal collection tool."""

from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1] / "src" / "adanos"


def test_no_module_names_twscrape():
    hits = [str(p.relative_to(PACKAGE)) for p in PACKAGE.rglob("*.py") if "twscrape" in p.read_text(encoding="utf-8").lower()]
    assert hits == []

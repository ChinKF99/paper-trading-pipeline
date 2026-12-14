import pytest

from src.universe import load_universe


def write_config(tmp_path, text):
    path = tmp_path / "universe.yaml"
    path.write_text(text)
    return path


def test_tickers_are_cleaned_and_uppercased(tmp_path):
    path = write_config(tmp_path, "benchmark: spy\ntickers:\n  - aapl\n  - ' msft '\n")
    result = load_universe(path)
    assert result["tickers"] == ["AAPL", "MSFT"]
    assert result["benchmark"] == "SPY"


def test_duplicate_tickers_are_rejected(tmp_path):
    path = write_config(tmp_path, "benchmark: SPY\ntickers:\n  - AAPL\n  - aapl\n")
    with pytest.raises(ValueError):
        load_universe(path)


def test_benchmark_is_added_once(tmp_path):
    path = write_config(tmp_path, "benchmark: SPY\ntickers:\n  - AAPL\n  - SPY\n")
    result = load_universe(path)
    assert result["all_symbols"].count("SPY") == 1
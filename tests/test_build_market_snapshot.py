import pytest

from main import build_market_snapshot


def prepare_snapshot(monkeypatch, instrument_prices, benchmark_prices):
    instruments = {
        "instrument": {"ticker": "AAPL", "name": "Apple"},
        "benchmark": {"ticker": "SP500", "name": "S&P 500"},
    }

    monkeypatch.setattr("main.load_instruments", lambda: instruments)

    def fake_fetch_prices(ticker, mode):
        if ticker == "AAPL":
            return instrument_prices
        return benchmark_prices

    monkeypatch.setattr("main.fetch_bloomberg_prices", fake_fetch_prices)


def test_build_market_snapshot_nominal(monkeypatch):
    instrument_prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
    ]
    benchmark_prices = [
        {"date": "2026-09-01", "ticker": "SP500", "close": 5000.0},
        {"date": "2026-09-02", "ticker": "SP500", "close": 5250.0},
    ]

    prepare_snapshot(monkeypatch, instrument_prices, benchmark_prices)
    resultat = build_market_snapshot()

    assert resultat["instrument"]["ticker"] == "AAPL"


def test_build_market_snapshot_known_value(monkeypatch):
    instrument_prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
    ]
    benchmark_prices = [
        {"date": "2026-09-01", "ticker": "SP500", "close": 5000.0},
        {"date": "2026-09-02", "ticker": "SP500", "close": 5250.0},
    ]

    prepare_snapshot(monkeypatch, instrument_prices, benchmark_prices)
    resultat = build_market_snapshot()

    assert resultat["instrument_return"] == pytest.approx(10.0)


def test_build_market_snapshot_single_element(monkeypatch):
    instrument_prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
    ]
    benchmark_prices = [
        {"date": "2026-09-01", "ticker": "SP500", "close": 5000.0},
    ]

    prepare_snapshot(monkeypatch, instrument_prices, benchmark_prices)
    resultat = build_market_snapshot()

    assert resultat["instrument_return"] == pytest.approx(0.0)


def test_build_market_snapshot_invalid_close_raises(monkeypatch):
    instrument_prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": "invalid"},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
    ]
    benchmark_prices = [
        {"date": "2026-09-01", "ticker": "SP500", "close": 5000.0},
        {"date": "2026-09-02", "ticker": "SP500", "close": 5250.0},
    ]

    prepare_snapshot(monkeypatch, instrument_prices, benchmark_prices)

    with pytest.raises(ValueError):
        build_market_snapshot()

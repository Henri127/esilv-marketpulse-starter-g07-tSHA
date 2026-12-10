import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series_nominal():
    instrument = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 105.0},
    ]
    benchmark = [
        {"date": "2026-09-02", "ticker": "SP500", "close": 5000.0},
        {"date": "2026-09-03", "ticker": "SP500", "close": 5050.0},
    ]

    aligned_inst, aligned_bench = align_series(instrument, benchmark)

    assert len(aligned_inst) == 1
    assert len(aligned_bench) == 1
    assert aligned_inst[0]["date"] == "2026-09-02"
    assert aligned_bench[0]["date"] == "2026-09-02"


def test_calculate_period_return_known_value():
    prices = [{"close": 100.0}, {"close": 115.0}]
    result = calculate_period_return(prices)

    assert result == pytest.approx(15.0)


def test_calculate_period_return_single_element():
    prices = [{"close": 250.0}]
    result = calculate_period_return(prices)
    assert result == pytest.approx(0.0)


def row(date, close, ticker="AAPL"):
    return {"date": date, "ticker": ticker, "close": close}


def test_calculate_period_return_invalid_close_raises():
    prices = [{"close": "invalid"}, {"close": 100.0}]
    with pytest.raises(ValueError):
        calculate_period_return(prices)


def test_calculate_relative_performance_known_value():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_base_100_starts_at_100():
    prices = [row("2026-09-01", 250.0), row("2026-09-02", 255.0)]
    result = calculate_base_100(prices)
    assert result[0]["value"] == pytest.approx(100.0)
    assert result[1]["value"] == pytest.approx(102.0)


def test_calculate_average_close_nominal():
    from analytics import calculate_average_close

    prices = [{"close": 100.0}, {"close": 110.0}]
    assert calculate_average_close(prices) == pytest.approx(105.0)

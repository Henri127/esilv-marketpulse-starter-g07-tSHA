import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def row(date, close, ticker="AAPL"):
    return {"date": date, "ticker": ticker, "close": close}


def test_calculate_period_return_nominal():
    prices = [row("2026-09-01", 100.0), row("2026-09-30", 110.0)]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_period_return_known_value():
    prices = [row("2026-09-01", 250.0), row("2026-09-30", 266.2)]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_relative_performance_known_value():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_base_100_starts_at_100():
    prices = [row("2026-09-01", 250.0), row("2026-09-02", 255.0)]
    result = calculate_base_100(prices)
    assert result[0]["value"] == pytest.approx(100.0)
    assert result[1]["value"] == pytest.approx(102.0)


def test_align_series_keeps_common_dates_only():
    instrument = [row("2026-09-01", 1.0), row("2026-09-02", 2.0)]
    benchmark = [row("2026-09-02", 3.0, "SP500"), row("2026-09-03", 4.0, "SP500")]
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [r["date"] for r in aligned_instrument] == ["2026-09-02"]
    assert [r["date"] for r in aligned_benchmark] == ["2026-09-02"]


def test_calculate_period_return_empty_list_raises():
    with pytest.raises(IndexError):
        calculate_period_return([])


def test_calculate_average_close_nominal():
    from analytics import calculate_average_close

    prices = [row("2026-09-01", 100.0), row("2026-09-02", 110.0)]
    assert calculate_average_close(prices) == pytest.approx(105.0)

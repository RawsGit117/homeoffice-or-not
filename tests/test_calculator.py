import pytest
from src.calculator import calculate_daily_allowance, calculate_yearly_summary

def test_office_under_20km():
    assert calculate_daily_allowance("office", 15) == 4.50

def test_office_over_20km():
    # 20 * 0.30 (6.00) + 10 * 0.38 (3.80) = 9.80
    assert calculate_daily_allowance("office", 30) == 9.80

def test_homeoffice_allowance():
    assert calculate_daily_allowance("homeoffice") == 6.00

def test_negative_distance_raises_error():
    with pytest.raises(ValueError):
        calculate_daily_allowance("office", -5)

def test_yearly_summary_caps_homeoffice_at_210_days():
    entries = [{"status": "homeoffice"} for _ in range(220)]
    summary = calculate_yearly_summary(entries)

    assert summary["homeoffice_days"] == 220
    assert summary["counted_homeoffice_days"] == 210
    assert summary["homeoffice_allowance_eur"] == 1260.00

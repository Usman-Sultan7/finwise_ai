from src.financial_calculator import calculate_financials


def test_basic_ratios():
    r = calculate_financials(1000, {"Food": 300, "Rent": 400}, 200)
    assert r["total_expenses"] == 700
    assert r["remaining_income"] == 300
    assert r["savings_ratio"] == 20.0
    assert r["expense_ratio"] == 70.0
    assert r["preliminary_score"] == 80  # 50 base + 30 for saving 20%+


def test_zero_income_does_not_crash():
    r = calculate_financials(0, {"Food": 100}, 0)
    assert r["savings_ratio"] == 0.0
    assert r["expense_ratio"] == 100.0


def test_score_stays_between_0_and_100():
    r = calculate_financials(1000, {"Rent": 950}, 0)
    assert 0 <= r["preliminary_score"] <= 100

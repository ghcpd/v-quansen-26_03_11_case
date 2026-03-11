"""Tests for the annuity calculation in ptxboa.utils."""

from ptxboa.utils import annuity


def test_annuity_known_value():
    """Test annuity against a known financial calculation.

    For rate=0.08, periods=20, value=1000:
    PMT = PV * r / (1 - (1+r)^-n) = 1000 * 0.08 / (1 - 1/1.08^20)
    = 80 / (1 - 0.21455) = 80 / 0.78546 ≈ 101.852
    """
    result = annuity(0.08, 20, 1000)
    assert abs(result - 101.852) < 0.01, f"Expected ~101.852 but got {result}"


def test_annuity_single_period():
    """With one period, annuity payment should equal value * (1 + rate).

    PMT = PV * r / (1 - 1/(1+r)) = PV * r / (r/(1+r)) = PV * (1+r)
    """
    rate = 0.05
    value = 500.0
    result = annuity(rate, 1, value)
    expected = value * (1 + rate)  # = 525.0
    assert abs(result - expected) < 0.001, f"Expected {expected} but got {result}"


def test_annuity_symmetry_with_zero_rate():
    """When rate is 0, annuity is simply value / periods.

    Also verify that a small positive rate gives a result slightly
    larger than the zero-rate case (due to interest).
    """
    value = 1200.0
    periods = 12
    zero_rate_result = annuity(0, periods, value)
    assert abs(zero_rate_result - 100.0) < 0.001

    small_rate_result = annuity(0.01, periods, value)
    # With positive interest, each payment must be larger than simple division
    assert small_rate_result > zero_rate_result, (
        f"With positive rate, annuity ({small_rate_result}) should exceed "
        f"zero-rate ({zero_rate_result})"
    )

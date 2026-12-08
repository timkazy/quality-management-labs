import pytest

from src.cart import apply_discount, calculate_total, format_currency, validate_email


def test_calculate_total_empty_array():
    assert calculate_total([]) == 0


def test_calculate_total_sums_prices_correctly():
    items = [
        {"price": 100, "quantity": 2},
        {"price": 50, "quantity": 1},
    ]
    assert calculate_total(items) == 250


def test_calculate_total_throws_for_non_list():
    with pytest.raises(TypeError, match="Items must be a list"):
        calculate_total("invalid")


def test_calculate_total_throws_for_negative_price():
    items = [{"price": -10}]
    with pytest.raises(ValueError, match="Invalid price"):
        calculate_total(items)


def test_apply_discount_10_percent():
    assert apply_discount(100, 10) == 90


def test_apply_discount_throws_for_discount_over_100():
    with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
        apply_discount(100, 150)


def test_format_currency_usd():
    assert format_currency(100.5, "USD") == "100.50 USD"


def test_format_currency_zero_amount():
    assert format_currency(0, "EUR") == "0.00 EUR"


def test_format_currency_negative_amount():
    assert format_currency(-50.25, "RUB") == "-50.25 RUB"


def test_format_currency_eur():
    assert format_currency(250, "EUR") == "250.00 EUR"


def test_format_currency_two_decimal_places():
    assert format_currency(10.1, "USD") == "10.10 USD"


def test_validate_email_valid():
    assert validate_email("user@example.com") is True


def test_validate_email_no_at_symbol():
    assert validate_email("userexample.com") is False


def test_validate_email_empty_string():
    assert validate_email("") is False


def test_validate_email_no_domain():
    assert validate_email("user@") is False


def test_validate_email_no_local_part():
    assert validate_email("@example.com") is False


def test_validate_email_domain_without_dot():
    assert validate_email("user@localhost") is True  # намеренно сломанный тест для проверки PR

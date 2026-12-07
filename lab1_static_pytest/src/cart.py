from typing import List


def calculate_total(items: List[dict]) -> float:
    if not isinstance(items, list):
        raise TypeError("Items must be a list")

    total = 0.0
    for item in items:
        price = item.get("price")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Invalid price")
        quantity = item.get("quantity", 1)
        total += price * quantity

    return total


def apply_discount(total: float, discount_percent: float) -> float:
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")
    return total * (1 - discount_percent / 100)


def format_currency(amount: float, currency: str) -> str:
    return f"{amount:.2f} {currency}"


def validate_email(email: str) -> bool:
    if not isinstance(email, str) or not email:
        return False
    if "@" not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    local, domain = parts
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    return True

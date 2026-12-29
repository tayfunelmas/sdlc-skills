"""Prices of an order, in cents."""

BULK_QUANTITY = 10
BULK_DISCOUNT_PERCENT = 10


def order_total(quantity, unit_price):
    """Return the total of an order in cents, with the bulk discount applied."""
    total = quantity * unit_price
    if quantity > BULK_QUANTITY:
        total -= total * BULK_DISCOUNT_PERCENT // 100
    return total

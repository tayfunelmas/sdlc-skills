"""Prices of an order, in cents."""

BULK_QUANTITY = 10
BULK_DISCOUNT_PERCENT = 10


def order_discount(quantity, unit_price):
    """Return the bulk discount of an order in cents, rounded down."""
    if quantity < BULK_QUANTITY:
        return 0
    return quantity * unit_price * BULK_DISCOUNT_PERCENT // 100


def order_total(quantity, unit_price):
    """Return the total of an order in cents, with the bulk discount applied."""
    return quantity * unit_price - order_discount(quantity, unit_price)

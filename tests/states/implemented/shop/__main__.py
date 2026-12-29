"""Command line: python3 -m shop <quantity> <unit price in cents>"""

import sys

from shop.pricing import order_discount, order_total


def main(arguments):
    quantity, unit_price = (int(argument) for argument in arguments)
    print(f"Discount: {order_discount(quantity)}")
    print(f"Total: {order_total(quantity, unit_price)}")


if __name__ == "__main__":
    main(sys.argv[1:])

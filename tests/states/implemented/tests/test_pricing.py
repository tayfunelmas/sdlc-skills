import unittest

from shop.pricing import order_discount, order_total


class OrderTotalTest(unittest.TestCase):
    def test_small_order_has_no_discount(self):
        self.assertEqual(order_total(9, 100), 900)

    def test_order_of_exactly_ten_items_gets_the_discount(self):
        self.assertEqual(order_total(10, 100), 900)

    def test_large_order_gets_the_discount(self):
        self.assertEqual(order_total(11, 100), 990)


class OrderDiscountTest(unittest.TestCase):
    def test_discount_starts_at_ten_items(self):
        self.assertEqual(order_discount(9, 100), 0)
        self.assertEqual(order_discount(10, 100), 100)


if __name__ == "__main__":
    unittest.main()

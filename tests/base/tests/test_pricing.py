import unittest

from shop.pricing import order_total


class OrderTotalTest(unittest.TestCase):
    def test_small_order_has_no_discount(self):
        self.assertEqual(order_total(9, 100), 900)

    def test_large_order_gets_the_discount(self):
        self.assertEqual(order_total(11, 100), 990)


if __name__ == "__main__":
    unittest.main()

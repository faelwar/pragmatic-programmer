import unittest

from shop.checkout import apply_discount, checkout, shipping_cost


class FakeInventory:
    def __init__(self):
        self.reserved = []

    def reserve(self, sku, qty):
        self.reserved.append((sku, qty))


class ShippingTest(unittest.TestCase):
    def test_small_order_pays_shipping(self):
        self.assertEqual(shipping_cost(20), 15)

    def test_big_order_ships_free(self):
        self.assertEqual(shipping_cost(250), 0)


class DiscountTest(unittest.TestCase):
    def test_vip_pays_less(self):
        self.assertLess(apply_discount(200, {"vip": True}), 200)

    def test_regular_pays_full(self):
        self.assertEqual(apply_discount(200, {}), 200)


class CheckoutTest(unittest.TestCase):
    def test_empty_cart_rejected(self):
        with self.assertRaises(ValueError):
            checkout([], {}, FakeInventory())

    def test_checkout_returns_a_total(self):
        items = [{"sku": "A1", "price": 30, "qty": 2}]
        total = checkout(items, {}, FakeInventory())
        self.assertGreater(total, 0)


if __name__ == "__main__":
    unittest.main()

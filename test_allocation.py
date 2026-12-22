from copy import deepcopy
import unittest

from data import ORDERS, PRODUCTS
from main import allocate_orders, allocate_orders_optimized


def product(product_id, stock):
    return {"id": product_id, "name": product_id, "stock": stock}


def order(order_id, product_id, quantity, priority=1):
    return {
        "id": order_id,
        "product_id": product_id,
        "quantity": quantity,
        "priority": priority,
    }


class TestAllocation(unittest.TestCase):
    allocate = staticmethod(allocate_orders)

    def test_sample_data(self):
        actual = self.allocate(deepcopy(PRODUCTS), deepcopy(ORDERS))
        self.assertEqual(actual, {
            "allocated": ["O02", "O03", "O05", "O08"],
            "rejected": [
                {"order_id": "O04", "reason": "unknown_product"},
                {"order_id": "O07", "reason": "insufficient_stock"},
                {"order_id": "O01", "reason": "insufficient_stock"},
                {"order_id": "O06", "reason": "insufficient_stock"},
            ],
            "remaining_stock": {"P100": 0, "P200": 3, "P300": 0, "P400": 0},
        })

    def test_sufficient_stock(self):
        result = self.allocate([product("A", 5)], [order("1", "A", 2)])
        self.assertEqual(result, {
            "allocated": ["1"], "rejected": [], "remaining_stock": {"A": 3}
        })

    def test_exact_stock(self):
        result = self.allocate([product("A", 3)], [order("1", "A", 3)])
        self.assertEqual(result, {
            "allocated": ["1"], "rejected": [], "remaining_stock": {"A": 0}
        })

    def test_insufficient_stock_no_partial_delivery(self):
        result = self.allocate([product("A", 2)], [order("1", "A", 3)])
        self.assertEqual(result, {
            "allocated": [],
            "rejected": [{"order_id": "1", "reason": "insufficient_stock"}],
            "remaining_stock": {"A": 2},
        })

    def test_unknown_product(self):
        result = self.allocate([product("A", 2)], [order("1", "B", 1)])
        self.assertEqual(result, {
            "allocated": [],
            "rejected": [{"order_id": "1", "reason": "unknown_product"}],
            "remaining_stock": {"A": 2},
        })

    def test_high_priority_first(self):
        products = [product("A", 4)]
        orders = [order("low", "A", 4, 1), order("high", "A", 4, 3)]
        self.assertEqual(self.allocate(products, orders), {
            "allocated": ["high"],
            "rejected": [{"order_id": "low", "reason": "insufficient_stock"}],
            "remaining_stock": {"A": 0},
        })

    def test_equal_priority_preserves_input_order(self):
        products = [product("A", 3)]
        orders = [order("z", "A", 2, 2), order("a", "A", 2, 2)]
        self.assertEqual(self.allocate(products, orders), {
            "allocated": ["z"],
            "rejected": [{"order_id": "a", "reason": "insufficient_stock"}],
            "remaining_stock": {"A": 1},
        })

    def test_empty_orders(self):
        self.assertEqual(self.allocate([product("A", 2)], []), {
            "allocated": [], "rejected": [], "remaining_stock": {"A": 2}
        })

    def test_empty_products(self):
        self.assertEqual(self.allocate([], [order("1", "A", 1)]), {
            "allocated": [],
            "rejected": [{"order_id": "1", "reason": "unknown_product"}],
            "remaining_stock": {},
        })

    def test_input_unchanged_and_repeatable(self):
        products = deepcopy(PRODUCTS)
        orders = deepcopy(ORDERS)
        original_products = deepcopy(products)
        original_orders = deepcopy(orders)
        first = self.allocate(products, orders)
        second = self.allocate(products, orders)
        self.assertEqual(first, second)
        self.assertEqual(products, original_products)
        self.assertEqual(orders, original_orders)


class TestOptimizedAllocation(TestAllocation):
    allocate = staticmethod(allocate_orders_optimized)


if __name__ == "__main__":
    unittest.main()

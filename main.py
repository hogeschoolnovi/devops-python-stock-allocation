from pprint import pprint

from data import ORDERS, PRODUCTS


def allocate_orders(products, orders):
    """Verwerk bestellingen met een productenlijst."""
    stock = [product.copy() for product in products]
    allocated = []
    rejected = []

    for order in sorted(orders, key=lambda order: order["priority"], reverse=True):
        # Zoek het product door de lijst te doorlopen.
        found = None
        for product in stock:
            if product["id"] == order["product_id"]:
                found = product
                break

        if found is None:
            rejected.append({"order_id": order["id"], "reason": "unknown_product"})
        elif found["stock"] < order["quantity"]:
            rejected.append({"order_id": order["id"], "reason": "insufficient_stock"})
        else:
            found["stock"] -= order["quantity"]
            allocated.append(order["id"])

    return {
        "allocated": allocated,
        "rejected": rejected,
        "remaining_stock": {product["id"]: product["stock"] for product in stock},
    }


def allocate_orders_optimized(products, orders):
    """Verwerk dezelfde bestellingen met een dictionary."""
    # Gebruik product-ID's als sleutels en de voorraad als waarde.
    stock = {product["id"]: product["stock"] for product in products}
    allocated = []
    rejected = []

    for order in sorted(orders, key=lambda order: order["priority"], reverse=True):
        product_id = order["product_id"]
        # Zoek direct op ID, zonder de lijst opnieuw te doorlopen.
        if product_id not in stock:
            rejected.append({"order_id": order["id"], "reason": "unknown_product"})
        elif stock[product_id] < order["quantity"]:
            rejected.append({"order_id": order["id"], "reason": "insufficient_stock"})
        else:
            stock[product_id] -= order["quantity"]
            allocated.append(order["id"])

    return {"allocated": allocated, "rejected": rejected, "remaining_stock": stock}


if __name__ == "__main__":
    print("Oorspronkelijke implementatie:")
    pprint(allocate_orders(PRODUCTS, ORDERS), sort_dicts=False)
    print("\nGeoptimaliseerde implementatie:")
    pprint(allocate_orders_optimized(PRODUCTS, ORDERS), sort_dicts=False)

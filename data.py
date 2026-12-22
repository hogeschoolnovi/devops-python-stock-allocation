"""Fictieve voorraad en bestellingen voor de webshop."""

PRODUCTS = [
    {"id": "P100", "name": "Toetsenbord", "stock": 8},
    {"id": "P200", "name": "Muis", "stock": 5},
    {"id": "P300", "name": "Webcam", "stock": 0},
    {"id": "P400", "name": "Headset", "stock": 3},
]

ORDERS = [
    {"id": "O01", "product_id": "P100", "quantity": 5, "priority": 1},
    {"id": "O02", "product_id": "P100", "quantity": 4, "priority": 3},
    {"id": "O03", "product_id": "P200", "quantity": 2, "priority": 2},
    {"id": "O04", "product_id": "P999", "quantity": 1, "priority": 3},
    {"id": "O05", "product_id": "P100", "quantity": 4, "priority": 2},
    {"id": "O06", "product_id": "P300", "quantity": 1, "priority": 1},
    {"id": "O07", "product_id": "P200", "quantity": 4, "priority": 2},
    {"id": "O08", "product_id": "P400", "quantity": 3, "priority": 1},
]

from pprint import pprint

from data import ORDERS, PRODUCTS


def allocate_orders(products, orders):
    """Verwerk bestellingen met een productenlijst.

    Retourneer een dictionary met allocated, rejected en remaining_stock.
    Laat de oorspronkelijke producten en bestellingen ongewijzigd.
    """
    # Challenge 1: beschrijf hier je oplossingsstappen.
    # Challenge 2: implementeer hier het algoritme.
    raise NotImplementedError


def allocate_orders_optimized(products, orders):
    """Verwerk dezelfde bestellingen met een efficiëntere datastructuur."""
    # Challenge 4: optimaliseer het zoeken naar producten.
    raise NotImplementedError


if __name__ == "__main__":
    pprint(allocate_orders(PRODUCTS, ORDERS), sort_dicts=False)


# Challenge 5: verantwoord je technische keuzes hier.

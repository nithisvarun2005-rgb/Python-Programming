"""Day 14 - Set 2: Retail Inventory Manager"""

from collections import deque
from functools import total_ordering
from typing import Generic, TypeVar

T = TypeVar("T")

@total_ordering
class Product:

    def __init__(self, sku, name, category, stock, price):

        self.sku = sku
        self.name = name
        self.category = category
        self.stock = stock
        self.price = price

    def __eq__(self, other):

        if not isinstance(other, Product):
            return NotImplemented

        return self.sku == other.sku

    def __lt__(self, other):

        if not isinstance(other, Product):
            return NotImplemented

        return self.sku < other.sku

    def __str__(self):

        return (
            f"{self.sku} | {self.name} | "
            f"{self.category} | Stock: {self.stock} | "
            f"Price: ₹{self.price:.2f}"
        )

    def __repr__(self):

        return (
            f"Product({self.sku!r}, {self.name!r}, "
            f"{self.category!r}, {self.stock!r}, "
            f"{self.price!r})"
        )


class Supplier:

    def __init__(self, supplier_id, name):

        self.supplier_id = supplier_id
        self.name = name

    def __str__(self):

        return f"{self.supplier_id} - {self.name}"

    def __repr__(self):

        return (
            f"Supplier({self.supplier_id!r}, "
            f"{self.name!r})"
        )


class Repository(Generic[T]):

    def __init__(self):

        self.items: dict[str, T] = {}

    def add(self, key: str, item: T):

        if key in self.items:
            raise ValueError(f"{key} already exists")

        self.items[key] = item

    def get(self, key: str) -> T:

        if key not in self.items:
            raise KeyError(f"{key} not found")

        return self.items[key]

    def update(self, key: str, item: T):

        if key not in self.items:
            raise KeyError(f"{key} not found")

        self.items[key] = item

    def remove(self, key: str):

        if key not in self.items:
            raise KeyError(f"{key} not found")

        return self.items.pop(key)

    def all(self):

        return list(self.items.values())


class InventoryManager:

    def __init__(self):

        self.inventory: dict[str, Product] = {}

        self.activity_log = deque(maxlen=10)

    def add_product(self, product):

        if product.sku in self.inventory:
            raise ValueError("Product already exists")

        self.inventory[product.sku] = product

        self.activity_log.append(
            f"Added {product.sku}: {product.stock} units"
        )

    def update_stock(self, sku, quantity):

        if sku not in self.inventory:
            raise KeyError("Product not found")

        product = self.inventory[sku]

        old_stock = product.stock

        product.stock = quantity

        self.activity_log.append(
            f"Updated {sku}: {old_stock} -> {quantity}"
        )

    def remove_product(self, sku):

        if sku not in self.inventory:
            raise KeyError("Product not found")

        product = self.inventory.pop(sku)

        self.activity_log.append(
            f"Removed {sku}"
        )

        return product

    def low_stock_products(self, limit=10):

        return [
            product
            for product in self.inventory.values()
            if product.stock < limit
        ]

    def sort_products(self):

        return sorted(
            self.inventory.values(),
            key=lambda product: (
                product.category,
                -product.stock,
                product.name.casefold()
            )
        )

    def display_inventory(self):

        for product in self.inventory.values():
            print(product)

    def display_activity(self):

        print("\nRecent Stock Movements:")

        for activity in self.activity_log:
            print(activity)


def demonstrate_integer_caching():

    print("\n--- Integer Caching ---")

    first = 100
    second = 100

    third = 1000
    fourth = 1000

    print("first == second:", first == second)
    print("first is second:", first is second)

    print("third == fourth:", third == fourth)
    print("third is fourth:", third is fourth)

    print(
        "== compares values, whereas is compares "
        "object identity."
    )

    print(
        "Do not depend on integer identity for "
        "program logic; caching is an implementation detail."
    )


def main():

    print("=" * 60)
    print("RETAIL INVENTORY MANAGER")
    print("=" * 60)

    inventory = InventoryManager()

    products = [
        Product("P101", "Wireless Mouse", "Electronics", 25, 750),
        Product("P102", "Keyboard", "Electronics", 8, 1200),
        Product("P103", "USB Cable", "Accessories", 5, 250),
        Product("P104", "Laptop Stand", "Accessories", 15, 900),
        Product("P105", "Monitor", "Electronics", 4, 12500),
        Product("P106", "Notebook", "Stationery", 50, 80),
        Product("P107", "Pen", "Stationery", 100, 20),
        Product("P108", "Headphones", "Electronics", 7, 1800),
        Product("P109", "Mouse Pad", "Accessories", 12, 300),
        Product("P110", "Marker", "Stationery", 6, 45)
    ]


    print("\n--- 1. Adding Products ---")

    for product in products:

        inventory.add_product(product)

        print("Added:", product.name)

    print("\nTotal products:", len(inventory.inventory))


    print("\n--- 2. Dictionary Lookup ---")

    print(inventory.inventory["P101"])


    print("\n--- 3. Updating Stock ---")

    inventory.update_stock("P102", 20)

    print(inventory.inventory["P102"])


    print("\n--- 4. Removing Product ---")

    removed = inventory.remove_product("P110")

    print("Removed:", removed)

    print("\n--- 5. Low Stock Products ---")

    low_stock = inventory.low_stock_products(10)

    for product in low_stock:
        print(product)


    print("\n--- 6. Sorting Products ---")

    sorted_products = inventory.sort_products()

    for product in sorted_products:
        print(product)

    print("\n--- 7. Recent Activity Log ---")

    inventory.display_activity()

    print(
        "\nMaximum activity entries:",
        inventory.activity_log.maxlen
    )

    print("\n--- 8. Generic Repository: Product ---")

    product_repository = Repository[Product]()

    for product in inventory.inventory.values():

        product_repository.add(
            product.sku,
            product
        )

    print("Stored products:", len(product_repository.all()))

    print("Retrieved:", product_repository.get("P101"))

    print("\n--- 9. Generic Repository: Supplier ---")

    supplier_repository = Repository[Supplier]()

    supplier_repository.add(
        "S101",
        Supplier("S101", "ABC Electronics")
    )

    supplier_repository.add(
        "S102",
        Supplier("S102", "XYZ Traders")
    )

    for supplier in supplier_repository.all():
        print(supplier)

    print("\n--- 10. Total Ordering ---")

    product_a = Product(
        "P101", "Mouse", "Electronics", 10, 500
    )

    product_b = Product(
        "P102", "Keyboard", "Electronics", 15, 900
    )

    print("Product A == Product B:", product_a == product_b)
    print("Product A < Product B:", product_a < product_b)
    print("Product A > Product B:", product_a > product_b)
    print("Product A <= Product B:", product_a <= product_b)
    print("Product A >= Product B:", product_a >= product_b)

    demonstrate_integer_caching()

    print("\nAssignment completed successfully.")


if __name__ == "__main__":
    main()


"""Day 15 - Set 1: Order Validation Rules"""

from dataclasses import dataclass
from datetime import date, timedelta
from functools import partial, reduce
from typing import Callable


@dataclass
class Order:

    order_id: int
    customer: str
    amount: float
    pincode: str
    stock_available: int
    coupon_expiry: date
    payment_mode: str



# 1. Individual Validation Rules


def valid_amount(order):
    return order.amount > 0


def valid_pincode(order):
    return (
        len(order.pincode) == 6
        and order.pincode.isdigit()
    )


def stock_available(order):
    return order.stock_available > 0


def coupon_not_expired(order):
    return order.coupon_expiry >= date.today()


def valid_payment_mode(order):

    allowed_modes = {
        "UPI",
        "CARD",
        "COD",
        "NETBANKING"
    }

    return order.payment_mode.upper() in allowed_modes


# 2. Callable Combination Helpers


def and_(*rules):

    def combined(order):
        return all(rule(order) for rule in rules)

    return combined


def or_(*rules):

    def combined(order):
        return any(rule(order) for rule in rules)

    return combined


def negate(rule):

    def combined(order):
        return not rule(order)

    return combined


# 3. Tax Calculator


def calculate_tax(amount, tax_rate):

    return amount * tax_rate / 100




tamil_nadu_tax = partial(
    calculate_tax,
    tax_rate=18
)

karnataka_tax = partial(
    calculate_tax,
    tax_rate=12
)

kerala_tax = partial(
    calculate_tax,
    tax_rate=15
)


# 4. Order Lookup with None Handling


def find_order_by_id(orders, order_id):

    for order in orders:

        if order.order_id == order_id:
            return order

    return None


def display_order(orders, order_id):

  

    if order := find_order_by_id(orders, order_id):

        print("Order found:", order)

    else:

        print(f"Order {order_id} not found.")



# 5. Main Program

def main():

    print("=" * 65)
    print("ORDER VALIDATION RULES")
    print("=" * 65)

    today = date.today()

    orders = [

        Order(101, "Asha", 2500, "600001", 10,
              today + timedelta(days=10), "UPI"),

        Order(102, "Ravi", 1500, "560001", 5,
              today + timedelta(days=5), "CARD"),

        Order(103, "Meena", 3000, "682001", 8,
              today - timedelta(days=2), "COD"),

        Order(104, "Kiran", -500, "600002", 4,
              today + timedelta(days=5), "UPI"),

        Order(105, "Diya", 4500, "12345", 6,
              today + timedelta(days=5), "CARD"),

        Order(106, "Arun", 1200, "600003", 0,
              today + timedelta(days=5), "COD"),

        Order(107, "Nila", 5000, "560002", 10,
              today + timedelta(days=3), "CASH"),

        Order(108, "Vijay", 2200, "682002", 3,
              today + timedelta(days=7), "NETBANKING"),

        Order(109, "Priya", 1800, "600004", 5,
              today + timedelta(days=2), "UPI"),

        Order(110, "Surya", 3500, "560003", 7,
              today - timedelta(days=1), "CARD")
    ]

    print("\n--- 1. Original Orders ---")

    for order in orders:
        print(order)

    

    print("\n--- 2. Individual Validation Rules ---")

    rules = [
        ("Amount", valid_amount),
        ("Pincode", valid_pincode),
        ("Stock", stock_available),
        ("Coupon", coupon_not_expired),
        ("Payment", valid_payment_mode)
    ]

    for order in orders:

        print(f"\nOrder {order.order_id}:")

        for rule_name, rule in rules:

            print(
                f"{rule_name}:",
                "PASS" if rule(order) else "FAIL"
            )

 
    all_rules = and_(
        valid_amount,
        valid_pincode,
        stock_available,
        coupon_not_expired,
        valid_payment_mode
    )

    payment_or_stock_rule = or_(
        stock_available,
        valid_payment_mode
    )

    invalid_amount_rule = negate(valid_amount)

    print("\n--- 3. Combined Validation ---")

    valid_orders = list(
        filter(all_rules, orders)
    )

    print("Total orders:", len(orders))

    print("Valid orders:", len(valid_orders))

    print("Invalid orders:", len(orders) - len(valid_orders))

    print("\nValid order details:")

    for order in valid_orders:
        print(order)

    # Demonstrate OR

    print("\n--- OR Rule Demonstration ---")

    for order in orders[:3]:

        print(
            f"Order {order.order_id}:",
            payment_or_stock_rule(order)
        )

    # Demonstrate NOT

    print("\n--- Negate Rule Demonstration ---")

    for order in orders[:3]:

        print(
            f"Order {order.order_id} has invalid amount:",
            invalid_amount_rule(order)
        )


    # map() and reduce()
   

    print("\n--- 4. Total Payable Using map() ---")


    payable_amounts = list(
        map(
            lambda order: (
                order.amount * 0.90
                + calculate_tax(order.amount * 0.90, 18)
            ),
            valid_orders
        )
    )

    for order, payable in zip(valid_orders, payable_amounts):

        print(
            f"Order {order.order_id}: "
            f"₹{payable:.2f}"
        )

    total_payable = reduce(
        lambda total, amount: total + amount,
        payable_amounts,
        0.0
    )

    print(f"\nTotal payable: ₹{total_payable:.2f}")

    # Highest order value

    highest_order = reduce(
        lambda first, second:
            first if first.amount >= second.amount else second,
        valid_orders
    )

    print(
        f"Highest order value: "
        f"Order {highest_order.order_id} "
        f"- ₹{highest_order.amount:.2f}"
    )

 
    # partial()

    print("\n--- 5. State Tax Calculators Using partial() ---")

    sample_amount = 10000

    tax_calculators = {
        "Tamil Nadu": tamil_nadu_tax,
        "Karnataka": karnataka_tax,
        "Kerala": kerala_tax
    }

    for state, calculator in tax_calculators.items():

        tax = calculator(sample_amount)

        print(
            f"{state}: "
            f"Tax on ₹{sample_amount:.2f} = ₹{tax:.2f}"
        )

  
    # None Handling
   
    print("\n--- 6. None Handling ---")

    display_order(orders, 103)

    display_order(orders, 999)

    print("\nAssignment completed successfully.")


if __name__ == "__main__":
    main()


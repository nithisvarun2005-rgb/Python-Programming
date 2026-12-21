"""Day 15 - Set 2: Fee and Discount Engine"""

from functools import reduce


# 1. Callable Discount Class

class DiscountRule:

    def __init__(self, name, percentage):

        self.name = name
        self.percentage = percentage

    def __call__(self, amount):

        discount = amount * self.percentage / 100

        final_amount = amount - discount

        print(
            f"{self.name}: "
            f"{self.percentage}% discount = "
            f"₹{discount:.2f}, "
            f"Remaining = ₹{final_amount:.2f}"
        )

        return final_amount

    def configure(self, percentage):

        if not 0 <= percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")

        self.percentage = percentage


# 2. Student Class

class Student:

    def __init__(self, name, fee, score):

        self.name = name
        self.fee = fee
        self.score = score

    def __str__(self):

        return (
            f"{self.name} | "
            f"Fee: ₹{self.fee:.2f} | "
            f"Score: {self.score}"
        )

    def sort_key(self):

        return self.name.casefold()

    @classmethod
    def from_dictionary(cls, data):

        return cls(
            data["name"],
            data["fee"],
            data["score"]
        )


# 3. Original Procedural Function
def calculate_original_fee(fee, discounts):

    final_fee = fee

    for discount in discounts:

        if discount > 0:

            amount = final_fee * discount / 100

            final_fee = final_fee - amount

    return final_fee



# 4. Functional Refactored Function

def calculate_functional_fee(fee, discounts):

    valid_discounts = filter(
        lambda discount: discount > 0,
        discounts
    )

    return reduce(
        lambda current_fee, discount:
            current_fee * (1 - discount / 100),
        valid_discounts,
        fee
    )



# 5. Closure Demonstration
def demonstrate_late_binding():

    print("\n--- Closure Late-Binding Problem ---")

    discounts = [5, 10, 15]

    wrong_functions = []

    for discount in discounts:

        wrong_functions.append(
            lambda amount: amount * discount / 100
        )

    print("Without fix:")

    for function in wrong_functions:

        print(function(1000))

    correct_functions = []

    for discount in discounts:

        correct_functions.append(
            lambda amount, rate=discount:
                amount * rate / 100
        )

    print("\nWith fix:")

    for function in correct_functions:

        print(function(1000))


# 6. Main Program
def main():

    print("=" * 65)
    print("FEE AND DISCOUNT ENGINE")
    print("=" * 65)


    early_bird = DiscountRule("Early Bird", 10)

    sibling = DiscountRule("Sibling", 5)

    scholarship = DiscountRule("Scholarship", 20)

    discounts = [
        early_bird,
        sibling,
        scholarship
    ]

    original_fee = 50000

    # Callable Class
    print("\n--- 1. Callable Discount Rules ---")

    print("Original fee: ₹", original_fee)

    for discount in discounts:

        print(
            f"{discount.name} object callable:",
            callable(discount)
        )

    # Configure Discount
    print("\n--- 2. Configuring Discount Rules ---")

    early_bird.configure(15)

    print(
        "Updated Early Bird Discount:",
        early_bird.percentage,
        "%"
    )

   
    # Chain Discounts with reduce

    print("\n--- 3. Applying Discounts Using reduce() ---")

    print(f"Initial fee: ₹{original_fee:.2f}")

    final_fee = reduce(
        lambda amount, rule: rule(amount),
        discounts,
        original_fee
    )

    print(f"\nFinal fee: ₹{final_fee:.2f}")

    print("\nDiscount application order:")

    print("1. Early Bird")
    print("2. Sibling")
    print("3. Scholarship")

   
    # Original vs Functional
    print("\n--- 4. Procedural vs Functional Approach ---")

    sample_fee = 40000

    discount_values = [10, 5, 20, 0, -5]

    original_result = calculate_original_fee(
        sample_fee,
        discount_values
    )

    functional_result = calculate_functional_fee(
        sample_fee,
        discount_values
    )

    print("Original fee:", sample_fee)

    print("Discounts:", discount_values)

    print(f"Procedural result: ₹{original_result:.2f}")

    print(f"Functional result: ₹{functional_result:.2f}")

    print(
        "Results are equal:",
        abs(original_result - functional_result) < 0.000001
    )

    # Bound Methods
    print("\n--- 5. Bound Methods and Constructor References ---")

    student_data = [

        {"name": "Asha", "fee": 50000, "score": 90},

        {"name": "Ravi", "fee": 45000, "score": 85},

        {"name": "Meena", "fee": 55000, "score": 95},

        {"name": "Kiran", "fee": 40000, "score": 80}
    ]

    students = list(
        map(Student.from_dictionary, student_data)
    )

    print("Students created using constructor reference:")

    for student in students:
        print(student)


    sorted_students = sorted(
        students,
        key=students[0].sort_key
    )

    print("\nStudents sorted using bound method:")

    for student in sorted_students:
        print(student)

    # Pass bound methods to map()

    print("\nStudent names using bound method:")

    names = list(
        map(students[0].sort_key, students)
    )

    print(names)

   
    # Dictionary Dispatch

    print("\n--- 6. Dictionary Dispatch Table ---")

    operations = {

        "early_bird": early_bird,

        "sibling": sibling,

        "scholarship": scholarship
    }

    sample_amount = 10000

    selected_rule = "sibling"

    result = operations[selected_rule](sample_amount)

    print(
        f"Result using {selected_rule}: ₹{result:.2f}"
    )

    
    # Closure

    demonstrate_late_binding()

    # Unit-Test Style Assertions
    print("\n--- 7. Unit-Test Style Assertions ---")

    test_rule = DiscountRule("Test Discount", 10)

    assert test_rule(1000) == 900

    assert calculate_original_fee(
        1000, [10, 20]
    ) == 720

    assert calculate_functional_fee(
        1000, [10, 20]
    ) == 720

    assert test_rule.percentage == 10

    assert len(students) == 4

    assert sorted_students[0].name == "Asha"

    assert callable(test_rule)

    try:

        test_rule.configure(150)

    except ValueError:

        print("Invalid discount correctly rejected.")

    else:

        raise AssertionError("Invalid discount was accepted.")

    print("All assertions passed successfully.")

    print("\nAssignment completed successfully.")


if __name__ == "__main__":
    main()


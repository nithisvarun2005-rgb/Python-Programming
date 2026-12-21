"""Day 13 - Set 1: Customer Master De-duplication."""
from dataclasses import dataclass
from typing import NamedTuple, Protocol, runtime_checkable
import sys


class Customer:
    def __init__(self, name: str, email: str, phone: str = ""):
        self.name = self.clean_name(name)
        self.email = self.normalise_email(email)
        self.phone = phone.strip()

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return (
            f"Customer(name={self.name!r}, "
            f"email={self.email!r}, phone={self.phone!r})"
        )

    def __str__(self):
        return f"{self.name} <{self.email}> | Phone: {mask_phone(self.phone)}"

    @staticmethod
    def normalise_email(email):
        return email.strip().casefold()

    @staticmethod
    def clean_name(name):
        return " ".join(name.strip().split()).title()

    @staticmethod
    def is_valid_email(email):
        cleaned = Customer.normalise_email(email)
        return cleaned.count("@") == 1 and "." in cleaned.split("@")[-1]

    @classmethod
    def from_csv_line(cls, line):
        parts = [part.strip() for part in line.strip().split(",")]

        if len(parts) != 3:
            raise ValueError("CSV line must contain name,email,phone")

        if not cls.is_valid_email(parts[1]):
            raise ValueError("Invalid email address")

        return cls(parts[0], parts[1], parts[2])


@dataclass(frozen=True)
class CustomerValue:
    name: str
    email: str
    phone: str = ""

    def __post_init__(self):
        object.__setattr__(
            self, "name", Customer.clean_name(self.name)
        )
        object.__setattr__(
            self, "email", Customer.normalise_email(self.email)
        )
        object.__setattr__(self, "phone", self.phone.strip())


class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str = ""


@runtime_checkable
class Notifier(Protocol):

    def send(self, recipient: str, message: str) -> str:
        ...


class EmailNotifier:

    def send(self, recipient, message):
        return f"EMAIL to {recipient}: {message}"


class SmsNotifier:

    def send(self, recipient, message):
        return f"SMS to {recipient}: {message}"


def mask_phone(phone):

    digits = "".join(
        character for character in phone
        if character.isdigit()
    )

    if len(digits) <= 4:
        return "*" * len(digits)

    return "*" * (len(digits) - 4) + digits[-4:]


def demonstrate_string_behaviour():

    print("\n--- String Cleaning and Interning ---")

    raw_name = "   aSHA   kumAR  "
    cleaned_name = Customer.clean_name(raw_name)

    print("Original name:", repr(raw_name))
    print("Cleaned name:", cleaned_name)

    print("Original unchanged:",
          raw_name == "   aSHA   kumAR  ")

    first = "customer-channel"
    second = "customer-" + "channel"

    print("Before intern:", first is second)

    first = sys.intern(first)
    second = sys.intern(second)

    print("After intern:", first is second)


def main():

    print("CUSTOMER MASTER DE-DUPLICATION")

    customers = [
        Customer(
            "Asha Kumar",
            " ASHA@EXAMPLE.COM ",
            "+91 98765 43210"
        ),

        Customer(
            "Asha K",
            "asha@example.com",
            "9876543210"
        ),

        Customer(
            "Ravi Das",
            "ravi@example.com",
            "9123456789"
        ),

        Customer.from_csv_line(
            "Meena Rao, MEENA@example.com, 9988776655"
        )
    ]

    unique_customers = set(customers)

    print("\n--- Duplicate Removal ---")

    print("Records received:", len(customers))
    print("Unique customers:", len(unique_customers))

    for customer in sorted(
        unique_customers,
        key=lambda item: item.email
    ):
        print(customer)

    print("\nEqual objects have equal hashes:",
          hash(customers[0]) == hash(customers[1]))

    print("Customer repr:", repr(customers[0]))

    print("\n--- Frozen Dataclass vs NamedTuple ---")

    data_class_value = CustomerValue(
        "Asha Kumar",
        "ASHA@example.com",
        "9876543210"
    )

    tuple_value = CustomerTuple(
        "Asha Kumar",
        "asha@example.com",
        "9876543210"
    )

    print("Frozen dataclass:", data_class_value)
    print("NamedTuple:", tuple_value)

    print("Dataclass fields:",
          data_class_value.__dataclass_fields__.keys())

    print("NamedTuple fields:", tuple_value._fields)

    print("Memory usage:")

    print("Dataclass:", sys.getsizeof(data_class_value))
    print("NamedTuple:", sys.getsizeof(tuple_value))

    try:
        data_class_value.name = "Changed"
    except (AttributeError, TypeError) as error:
        print("Dataclass modification blocked:", type(error).__name__)

    try:
        tuple_value.name = "Changed"
    except AttributeError as error:
        print("NamedTuple modification blocked:", type(error).__name__)

    demonstrate_string_behaviour()

    print("\n--- Protocol Demonstration ---")

    notifiers: list[Notifier] = [
        EmailNotifier(),
        SmsNotifier()
    ]

    for notifier in notifiers:

        print(
            notifier.send(
                "asha@example.com",
                "Your account was updated."
            )
        )

        print(
            "Satisfies Notifier:",
            isinstance(notifier, Notifier)
        )

    print("\n--- Class Method and Static Method ---")

    customer = Customer.from_csv_line(
        "Kiran Shah,kiran@example.com,9000012345"
    )

    print(customer)

    print(
        "Valid email:",
        Customer.is_valid_email("kiran@example.com")
    )

    print(
        "Invalid email:",
        Customer.is_valid_email("not-an-email")
    )


if __name__ == "__main__":
    main()

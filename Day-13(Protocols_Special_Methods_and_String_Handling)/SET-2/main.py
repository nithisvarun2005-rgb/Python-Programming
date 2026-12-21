"""Day 13 - Set 2: Invoice Text Formatter."""

from dataclasses import dataclass
from io import StringIO
from time import perf_counter
from typing import Final, Protocol


TAX_RATE: Final[float] = 0.18


class Printable(Protocol):

    def __str__(self) -> str:
        ...


@dataclass
class InvoiceLine:

    description: str
    quantity: int
    unit_price: float

    @property
    def amount(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.description} x {self.quantity}"

    def __repr__(self):
        return (
            f"InvoiceLine(description={self.description!r}, "
            f"quantity={self.quantity!r}, "
            f"unit_price={self.unit_price!r})"
        )


@dataclass
class Invoice:

    invoice_number: str
    customer_name: str
    lines: list[InvoiceLine]

    @property
    def subtotal(self):
        return sum(line.amount for line in self.lines)

    @property
    def tax(self):
        return self.subtotal * TAX_RATE

    @property
    def total(self):
        return self.subtotal + self.tax

    def __str__(self):
        return (
            f"Invoice {self.invoice_number} "
            f"for {self.customer_name}"
        )

    def __repr__(self):
        return (
            f"Invoice(invoice_number={self.invoice_number!r}, "
            f"customer_name={self.customer_name!r}, "
            f"lines={self.lines!r})"
        )


def build_with_plus(lines):

    start = perf_counter()

    result = ""

    for line in lines:
        result += line + "\n"

    elapsed = perf_counter() - start

    return result, elapsed


def build_with_join(lines):

    start = perf_counter()

    result = "\n".join(lines) + "\n"

    elapsed = perf_counter() - start

    return result, elapsed


def build_with_stringio(lines):

    start = perf_counter()

    output = StringIO()

    for line in lines:
        output.write(line)
        output.write("\n")

    result = output.getvalue()

    elapsed = perf_counter() - start

    output.close()

    return result, elapsed


def format_invoice(invoice):

    template = f"""                 SAMPLE INVOICE
============================================================
Invoice No : {invoice.invoice_number}
Customer   : {invoice.customer_name}
------------------------------------------------------------
{'ITEM':<30}{'QTY':>6}{'UNIT PRICE':>14}{'AMOUNT':>12}
------------------------------------------------------------
"""

    rows = ""

    for line in invoice.lines:

        rows += (
            f"{line.description:<30}"
            f"{line.quantity:>6,}"
            f"{line.unit_price:>14,.2f}"
            f"{line.amount:>12,.2f}\n"
        )

    totals = f"""------------------------------------------------------------
{'Subtotal':>50}  ₹{invoice.subtotal:>10,.2f}
{'Tax (18%)':>50}  ₹{invoice.tax:>10,.2f}
{'TOTAL':>50}  ₹{invoice.total:>10,.2f}
============================================================
"""

    return template + rows + totals


def show_protocol(value: Printable):

    print("Printable protocol:", str(value))


class DeliveryNote:

    def __str__(self):
        return "Delivery note: items handed over to the customer."


class PaymentReceipt:

    def __str__(self):
        return "Payment receipt: payment received successfully."


def main():

    print("INVOICE TEXT FORMATTER")

    line_items = [
        f"Item {number:04d} - Product description"
        for number in range(1, 1001)
    ]

    plus_text, plus_time = build_with_plus(line_items)

    join_text, join_time = build_with_join(line_items)

    stringio_text, stringio_time = build_with_stringio(line_items)

    print("\n--- String Building Performance ---")

    print(
        f"{'Method':<18}"
        f"{'Time (seconds)':>18}"
        f"{'Characters':>16}"
    )

    print("-" * 52)

    results = [
        ("+=", plus_time, plus_text),
        ("join()", join_time, join_text),
        ("StringIO", stringio_time, stringio_text)
    ]

    for method, elapsed, result in results:

        print(
            f"{method:<18}"
            f"{elapsed:>18.6f}"
            f"{len(result):>16,}"
        )

    print(
        "All outputs identical:",
        plus_text == join_text == stringio_text
    )

    print("\n--- Sample Invoice ---")

    invoice = Invoice(
        "INV-1001",
        "Asha Kumar",
        [
            InvoiceLine("Wireless Mouse", 2, 749.50),
            InvoiceLine("Mechanical Keyboard", 1, 2499.00),
            InvoiceLine("USB-C Cable", 3, 299.00)
        ]
    )

    print(format_invoice(invoice))

    print("--- String and Representation Methods ---")

    print("str(invoice):", str(invoice))
    print("repr(invoice):", repr(invoice))

    print("str(invoice line):", str(invoice.lines[0]))
    print("repr(invoice line):", repr(invoice.lines[0]))

    print("\n--- Final Tax Constant ---")

    print(f"TAX_RATE = {TAX_RATE:.0%}")

    print(
        "Final indicates that TAX_RATE should not be reassigned."
    )

    print(
        "Static type checkers such as mypy or Pyright "
        "can detect reassignment."
    )

    print(
        "Python does not enforce Final at runtime."
    )

    print("\n--- Printable Protocol ---")

    show_protocol(DeliveryNote())

    show_protocol(PaymentReceipt())

    print(
        "Both unrelated classes satisfy Printable "
        "because they implement __str__."
    )


if __name__ == "__main__":
    main()

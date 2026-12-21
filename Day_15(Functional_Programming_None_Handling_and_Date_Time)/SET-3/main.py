"""Day 15 - Set 3: Invoice Due-Date and Time-Zone Calculator"""

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Optional
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


# 1. Invoice Class

@dataclass
class Invoice:

    invoice_id: int
    customer: str
    invoice_date: date
    amount: float

    @property
    def due_date(self):

        return self.invoice_date + timedelta(days=30)

    def overdue_days(self, current_date):

        difference = (current_date - self.due_date).days

        return max(0, difference)

    def __str__(self):

        return (
            f"Invoice {self.invoice_id} | "
            f"{self.customer} | "
            f"Amount: ₹{self.amount:.2f}"
        )

# 2. Invoice Lookup Using Optional

def find_invoice(
    invoices: list[Invoice],
    invoice_id: int
) -> Optional[Invoice]:

    for invoice in invoices:

        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def display_invoice(
    invoices: list[Invoice],
    invoice_id: int
):

    invoice = find_invoice(invoices, invoice_id)

    if invoice is None:

        print(f"Invoice {invoice_id} not found.")
        return

    print("Invoice found:", invoice)

    print("Due date:", invoice.due_date)

# 3. Next Working Day
  
def next_working_day(
    start_date: date,
    holidays: set[date]
) -> date:

    next_day = start_date + timedelta(days=1)

    while (
        next_day.weekday() >= 5
        or next_day in holidays
    ):

        next_day += timedelta(days=1)

    return next_day


# 4. Time-Zone Conversion

def convert_timestamp(
    timestamp: datetime,
    target_zone: str
) -> datetime:

    if timestamp.tzinfo is None:

        raise ValueError(
            "Timestamp must be timezone-aware."
        )

    target_timezone = ZoneInfo(target_zone)

    return timestamp.astimezone(target_timezone)


def demonstrate_timezones():

    print("\n--- 1. Time-Zone Conversion ---")

    utc_timestamp = datetime(
        2026, 10, 14, 12, 30,
        tzinfo=timezone.utc
    )

    print("Original UTC:", utc_timestamp)

    kolkata_time = convert_timestamp(
        utc_timestamp,
        "Asia/Kolkata"
    )

    new_york_time = convert_timestamp(
        utc_timestamp,
        "America/New_York"
    )

    print("Asia/Kolkata:", kolkata_time)

    print("America/New_York:", new_york_time)

    print("\n--- 2. Additional Time-Zone Cases ---")

    test_cases = [

        datetime(
            2026, 1, 14, 12, 0,
            tzinfo=timezone.utc
        ),

        datetime(
            2026, 7, 14, 12, 0,
            tzinfo=timezone.utc
        ),

        datetime(
            2026, 10, 14, 18, 30,
            tzinfo=timezone.utc
        ),

        datetime(
            2026, 3, 8, 6, 30,
            tzinfo=timezone.utc
        ),

        datetime(
            2026, 11, 1, 5, 30,
            tzinfo=timezone.utc
        )
    ]

    for number, timestamp in enumerate(
        test_cases,
        start=1
    ):

        print(f"\nCase {number}")

        print("UTC:", timestamp)

        print(
            "Kolkata:",
            convert_timestamp(
                timestamp,
                "Asia/Kolkata"
            )
        )

        print(
            "New York:",
            convert_timestamp(
                timestamp,
                "America/New_York"
            )
        )

# 5. Main Program

def main():

    print("=" * 65)

    print("INVOICE DUE-DATE AND TIME-ZONE CALCULATOR")

    print("=" * 65)

    current_date = date(2026, 10, 14)

    invoices = [

        Invoice(
            101,
            "Asha",
            date(2026, 8, 1),
            25000
        ),

        Invoice(
            102,
            "Ravi",
            date(2026, 9, 1),
            15000
        ),

        Invoice(
            103,
            "Meena",
            date(2026, 9, 14),
            30000
        ),

        Invoice(
            104,
            "Kiran",
            date(2026, 10, 1),
            12000
        ),

        Invoice(
            105,
            "Diya",
            date(2026, 9, 10),
            45000
        ),

        Invoice(
            106,
            "Arun",
            date(2026, 10, 14),
            18000
        ),

        Invoice(
            107,
            "Nila",
            date(2026, 10, 15),
            22000
        )
    ]

    print("\n--- 1. Invoice Due-Date Calculation ---")

    print("Reference date:", current_date)

    for invoice in invoices:

        print("\n", invoice)

        print("Invoice date:", invoice.invoice_date)

        print("Due date:", invoice.due_date)

        print(
            "Overdue days:",
            invoice.overdue_days(current_date)
        )


    # Overdue invoice sorting
    print("\n--- 2. Overdue Invoice Sorting ---")

    overdue_invoices = [
        invoice
        for invoice in invoices
        if invoice.overdue_days(current_date) > 0
    ]

    sorted_overdue = sorted(
        overdue_invoices,
        key=lambda invoice: (
            -invoice.overdue_days(current_date),
            -invoice.amount
        )
    )

    print(
        f"{'INVOICE':<12}"
        f"{'CUSTOMER':<12}"
        f"{'OVERDUE DAYS':>15}"
        f"{'AMOUNT':>15}"
    )

    print("-" * 54)

    for invoice in sorted_overdue:

        print(
            f"{invoice.invoice_id:<12}"
            f"{invoice.customer:<12}"
            f"{invoice.overdue_days(current_date):>15}"
            f"{invoice.amount:>15,.2f}"
        )

  
    # Optional and None handling

    print("\n--- 3. Optional Invoice Lookup ---")

    display_invoice(invoices, 101)

    display_invoice(invoices, 999)

 
    # Working day calculation

    print("\n--- 4. Next Working Day Calculation ---")

    holidays = {
        date(2026, 10, 15),
        date(2026, 10, 16),
        date(2026, 10, 26)
    }

    test_dates = [

        date(2026, 10, 14),  

        date(2026, 10, 15),  

        date(2026, 10, 16),  

        date(2026, 10, 17),  

        date(2026, 10, 18),

        date(2026, 10, 25)   
    ]

    for test_date in test_dates:

        result = next_working_day(
            test_date,
            holidays
        )

        print(
            f"Start: {test_date} "
            f"({test_date.strftime('%A')}) "
            f"-> Next working day: {result} "
            f"({result.strftime('%A')})"
        )

    
    # Boundary cases


    print("\n--- 5. Due-Date Boundary Cases ---")

    boundary_invoices = [

        Invoice(
            201,
            "Customer A",
            date(2026, 9, 14),
            10000
        ),

        Invoice(
            202,
            "Customer B",
            date(2026, 9, 13),
            15000
        ),

        Invoice(
            203,
            "Customer C",
            date(2026, 9, 15),
            20000
        )
    ]

    for invoice in boundary_invoices:

        print(
            f"Invoice {invoice.invoice_id} | "
            f"Due: {invoice.due_date} | "
            f"Overdue: "
            f"{invoice.overdue_days(current_date)} days"
        )

  
    # Time-zone demonstrations

    demonstrate_timezones()

   
    # Naive datetime validation

    print("\n--- 6. Aware Datetime Validation ---")

    naive_timestamp = datetime(
        2026, 10, 14, 12, 30
    )

    try:

        convert_timestamp(
            naive_timestamp,
            "Asia/Kolkata"
        )

    except ValueError as error:

        print("Naive datetime rejected:", error)

    aware_timestamp = datetime.now(timezone.utc)

    print("Aware UTC datetime:", aware_timestamp)

    print("\nAssignment completed successfully.")


if __name__ == "__main__":

    try:

        main()

    except ZoneInfoNotFoundError as error:

        print("Time-zone database not available.")

        print("On Windows, install it using:")

        print("pip install tzdata")

        raise


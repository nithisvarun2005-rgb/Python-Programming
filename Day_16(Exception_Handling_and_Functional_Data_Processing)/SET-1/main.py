import csv
from collections import Counter


# 1. CUSTOM EXCEPTION HIERARCHY

class PaymentError(Exception):
    """Base exception for payment processing."""
    pass


class ValidationError(PaymentError):
    """Raised when payment validation fails."""
    pass


class ReconciliationError(PaymentError):
    """Raised when payment reconciliation fails."""
    pass


class InvalidAmountError(ValidationError):
    """Raised when payment amount is invalid."""
    pass


# 2. CUSTOM CONTEXT MANAGER

class AuditLogger:

    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, "a", encoding="utf-8")
        self.file.write("\n--- Payment Processing Started ---\n")
        return self

    def log(self, message):
        self.file.write(message + "\n")

    def __exit__(self, exception_type, exception_value, traceback):
        if exception_type:
            self.file.write(
                f"Processing stopped: {exception_value}\n"
            )
        else:
            self.file.write("Payment Processing Completed\n")

        self.file.close()

        return False


# 3. PAYMENT VALIDATION

def validate_payment(row):

    try:
        payment_id = row["payment_id"]
        amount_text = row["amount"]
        payment_mode = row["payment_mode"]

        if not payment_id:
            raise ValueError("Payment ID cannot be empty")

        try:
            amount = float(amount_text)
        except ValueError as error:
            raise InvalidAmountError(
                f"Invalid amount: {amount_text}"
            ) from error

        if amount <= 0:
            raise InvalidAmountError(
                f"Amount must be positive: {amount}"
            )

        if not payment_mode:
            raise ValueError("Payment mode cannot be empty")

        return {
            "payment_id": payment_id,
            "amount": amount,
            "payment_mode": payment_mode,
            "status": row["status"]
        }

    except KeyError as error:
        raise ValidationError(
            f"Missing required column: {error}"
        ) from error


# 4. PAYMENT FILE PROCESSING

def process_payments(filename):

    valid_payments = []
    errors = []

    with AuditLogger("audit.log") as audit:

        with open(filename, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row_number, row in enumerate(reader, start=2):

                try:
                    payment = validate_payment(row)

                    if payment["status"].upper() != "SUCCESS":
                        raise ReconciliationError(
                            "Payment status is not SUCCESS"
                        )

                    valid_payments.append(payment)

                    audit.log(
                        f"Row {row_number}: "
                        f"{payment['payment_id']} accepted"
                    )

                except InvalidAmountError as error:
                    errors.append({
                        "row": row_number,
                        "type": type(error).__name__,
                        "message": str(error)
                    })

                    audit.log(f"Row {row_number}: {error}")

                except ValidationError as error:
                    errors.append({
                        "row": row_number,
                        "type": type(error).__name__,
                        "message": str(error)
                    })

                    audit.log(f"Row {row_number}: {error}")

                except ReconciliationError as error:
                    errors.append({
                        "row": row_number,
                        "type": type(error).__name__,
                        "message": str(error)
                    })

                    audit.log(f"Row {row_number}: {error}")

                except ValueError as error:
                    errors.append({
                        "row": row_number,
                        "type": type(error).__name__,
                        "message": str(error)
                    })

                    audit.log(f"Row {row_number}: {error}")

                except PaymentError as error:
                    errors.append({
                        "row": row_number,
                        "type": type(error).__name__,
                        "message": str(error)
                    })

                    audit.log(f"Row {row_number}: {error}")

    return valid_payments, errors


# 5. ERROR SUMMARY USING COUNTER

def generate_error_summary(errors):

    error_counts = Counter(
        error["type"] for error in errors
    )

    return error_counts


# 6. TOTAL AMOUNT PER PAYMENT MODE
def calculate_mode_totals(payments):

    modes = {
        payment["payment_mode"]
        for payment in payments
    }

    totals = {
        mode: sum(
            payment["amount"]
            for payment in payments
            if payment["payment_mode"] == mode
        )
        for mode in modes
    }

    return totals


# 7. GENERATE ERROR SUMMARY REPORT

def save_error_report(errors, error_counts, mode_totals):

    with open(
        "error_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("PAYMENT ERROR SUMMARY REPORT\n")
        file.write("=" * 40 + "\n")

        file.write("\nFailures per Error Type:\n")

        for error_type, count in error_counts.items():
            file.write(f"{error_type}: {count}\n")

        file.write("\nTotal Amount per Payment Mode:\n")

        for mode, amount in mode_totals.items():
            file.write(f"{mode}: Rs. {amount:.2f}\n")

        file.write("\nDetailed Errors:\n")

        for error in errors:
            file.write(
                f"Row {error['row']} | "
                f"{error['type']} | "
                f"{error['message']}\n"
            )


# 8. MAIN FUNCTION

def main():

    print("=" * 60)
    print("PAYMENT FILE INGESTION SYSTEM")
    print("=" * 60)

    valid_payments, errors = process_payments("payments.csv")

    error_counts = generate_error_summary(errors)

    mode_totals = calculate_mode_totals(valid_payments)

    print("\n--- VALID PAYMENTS ---")

    for payment in valid_payments:
        print(payment)

    print("\n--- ERROR SUMMARY ---")

    for error_type, count in error_counts.items():
        print(f"{error_type}: {count}")

    print("\n--- PAYMENT MODE TOTALS ---")

    for mode, amount in mode_totals.items():
        print(f"{mode}: Rs. {amount:.2f}")

    print("\nTotal Records:", len(valid_payments) + len(errors))
    print("Valid Records:", len(valid_payments))
    print("Failed Records:", len(errors))

    save_error_report(errors, error_counts, mode_totals)

    print("\nError report generated: error_summary.txt")
    print("Audit log generated: audit.log")

    print("\nPayment processing completed successfully.")


if __name__ == "__main__":
    main()


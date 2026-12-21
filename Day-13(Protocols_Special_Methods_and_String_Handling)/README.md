# Set 1 – Customer Master De-duplication

## Business Scenario

A CRM team receives customer records from three
channels and needs to remove duplicate records reliably.

## Concepts Covered

1. Dunder Methods
   - __eq__
   - __hash__
   - __repr__
   - __str__

2. Dataclass and NamedTuple
   - Frozen dataclass
   - NamedTuple
   - Immutability
   - Memory comparison

3. String Handling
   - strip()
   - split()
   - casefold()
   - Phone number masking
   - String immutability
   - sys.intern()

4. Protocol
   - Notifier Protocol
   - EmailNotifier
   - SmsNotifier

5. Special Methods
   - @classmethod
   - @staticmethod

## Execution

Run the following command:

python customer_deduplication.py

## Expected Output

- Customer records received
- Duplicate customers removed
- Unique customer records
- Hash comparison
- Dataclass and NamedTuple comparison
- String cleaning and interning
- Email and SMS notification demonstration
- Email validation

## Conclusion

The program demonstrates how Python special
methods, dataclasses, protocols and string


# Set 2 – Invoice Text Formatter

## Business Scenario

A finance team needs plain-text invoices generated
for thousands of orders.

## Concepts Covered

1. String Building
   - += operator
   - join()
   - io.StringIO()
   - perf_counter()

2. String Formatting
   - F-strings
   - Aligned columns
   - Thousands separators
   - Currency symbol
   - Triple-quoted templates

3. Dunder Methods
   - __str__
   - __repr__

4. Typing
   - typing.Final
   - Constant declaration
   - Static type checking

5. Protocol
   - Printable Protocol
   - DeliveryNote class
   - PaymentReceipt class

## Execution

Run:

python invoice_formatter.py

## Expected Output

- String-building performance comparison
- Time taken by each method
- Sample invoice
- Subtotal
- Tax amount
- Total amount
- __str__ and __repr__ demonstration
- Final constant demonstration
- Printable Protocol demonstration

## Performance Comparison

The program compares three methods:

1. += repeatedly concatenates strings.
2. join() combines multiple strings.
3. StringIO writes text into an in-memory stream.

Execution time depends on the system and
Python version.

## Final Constant

TAX_RATE is declared using typing.Final.

Static type checkers can detect reassignment,
but Python does not enforce this restriction
during normal execution.

## Conclusion

The program demonstrates efficient string
handling, invoice formatting, special methods,
typing.Final and structural protocols.



# Set 3 – Attendance Report Generator

## Business Scenario

A training department prints batch attendance
reports and requires accurate comparison of
learner records.

## Concepts Covered

1. Dunder Methods
   - __eq__
   - __hash__
   - __repr__
   - __str__

2. Dictionary Keys
   - Learner equality
   - Course equality
   - Hashing
   - Duplicate key handling

3. String Formatting
   - center()
   - Padding
   - Alignment
   - F-string formatting
   - Percentage formatting

4. String Parsing and Validation
   - split()
   - strip()
   - Date validation
   - Malformed line detection

5. Frozen Dataclass
   - @dataclass(frozen=True)
   - Immutable attendance records

6. Static and Class Methods
   - @staticmethod
   - @classmethod
   - Creating Learner from dictionary

## Input Format

learner_id|learner_name|YYYY-MM-DD|P-or-A

Example:

L101|Asha|2024-03-01|P

P = Present
A = Absent

## Execution

Run:

python attendance_report.py

## Expected Output

- Learner equality and hashing
- Course equality and hashing
- Dictionary duplicate key demonstration
- Valid attendance records
- Malformed attendance lines
- Formatted attendance report
- Attendance percentage
- Frozen dataclass modification error
- Static method validation
- Class method demonstration

## Conclusion

The program demonstrates Python special methods,
string handling, immutable dataclasses and
class/static methods through an attendance
report generation system.
methods can be used to remove duplicate
customer records efficiently.

# Set 1 – Order Validation Rules

## Business Scenario

An e-commerce platform needs reusable validation
rules that can be combined for different order types.

## Concepts Covered

1. Functional Programming
   - Lambda
   - map()
   - filter()
   - functools.reduce()

2. Callable Functions
   - Individual validation functions
   - and() helper
   - or() helper
   - negate() helper

3. Partial Functions
   - functools.partial
   - State-specific tax calculators

4. Order Validation

   Five validation rules:

   - Amount must be positive.
   - Pincode must contain six digits.
   - Stock must be available.
   - Coupon must not be expired.
   - Payment mode must be allowed.

5. None Handling
   - Returning None when an order is missing
   - Guard clause
   - Walrus operator (:=)

## Execution

python order_validation.py

## Sample Data

The program contains 10 sample orders.

## Expected Output

- Original order records
- Individual validation results
- Combined validation results
- Valid and invalid orders
- map() payable calculations
- reduce() total payable
- Highest order value
- Three state-specific tax calculations
- Order lookup with None handling

## None Handling Comparison

### Before

if find_order_by_id(orders, 999) is not None:
    order = find_order_by_id(orders, 999)
    print(order)

### After

if order := find_order_by_id(orders, 999):
    print(order)
else:
    print("Order not found")

The after version avoids calling the lookup
function twice.

## Conclusion

The program demonstrates functional programming,
reusable validation rules, partial functions and



# Set 2 – Fee and Discount Engine

## Business Scenario

A school-management product calculates fees
using early-bird, sibling and scholarship discounts.

## Concepts Covered

1. Callable Classes
   - __call__()
   - callable()
   - DiscountRule class
   - Configurable discounts

2. Functional Programming
   - Lambda
   - map()
   - filter()
   - functools.reduce()

3. Discount Chaining
   - Early-bird discount
   - Sibling discount
   - Scholarship discount
   - Sequential discount application

4. Procedural vs Functional Programming
   - Loops and conditions
   - Lambda expressions
   - Comprehensions
   - Functional reduce()

5. Bound Methods and Constructor References
   - Class constructor references
   - Class methods
   - Bound methods
   - sorted()
   - map()

6. Dictionary Dispatch
   - Dictionary of callable objects
   - Selecting functions dynamically

7. Closure
   - Late-binding problem
   - Default argument solution

8. Unit Testing
   - assert statements
   - Invalid discount validation
   - Calculation verification

## Execution

python fee_discount_engine.py

## Discount Configuration

Early Bird: 15%
Sibling: 5%
Scholarship: 20%

The discounts are applied sequentially.

## Expected Output

- Callable DiscountRule objects
- Discount configuration
- Sequential discount calculation
- Procedural and functional comparison
- Student constructor reference
- Bound method sorting
- Dictionary dispatch
- Closure late-binding demonstration
- Successful assertions

## Conclusion

The program demonstrates callable classes,
functional programming, closures, bound methods
and reusable discount calculations.



# Set 3 – Invoice Due-Date and Time-Zone Calculator

## Business Scenario

A finance team calculates invoice due dates,
identifies overdue invoices and converts invoice
timestamps between different customer time zones.

## Concepts Covered

1. Date and Time
   - datetime
   - date
   - timedelta
   - Due-date calculation
   - Overdue-day calculation

2. Time-Zone Handling
   - UTC
   - Asia/Kolkata
   - America/New_York
   - zoneinfo
   - Time-zone-aware datetime
   - astimezone()

3. Working Day Calculation
   - weekday()
   - Weekend skipping
   - Holiday skipping
   - Next working day

4. None Handling
   - Optional[Invoice]
   - Returning None
   - Guard clauses
   - Safe invoice lookup

5. Sorting
   - sorted()
   - Lambda key
   - Overdue days descending
   - Invoice amount descending

## Execution

python invoice_due_date.py

## Invoice Due-Date Rule

Due Date = Invoice Date + 30 Days

Overdue Days = Current Date - Due Date

If the invoice is not overdue, the result is zero.

## Time-Zone Examples

- UTC to Asia/Kolkata
- UTC to America/New_York
- Winter time conversion
- Summer time conversion
- Daylight-saving boundary cases

## Aware Datetime

An aware datetime contains timezone information.

A naive datetime does not contain timezone
information and cannot reliably identify a
specific moment across different time zones.

## Expected Output

- Invoice due dates
- Overdue-day calculations
- Sorted overdue invoice list
- Optional invoice lookup
- Missing invoice handling
- Next working day calculation
- Holiday and weekend handling
- Five time-zone test cases
- Aware and naive datetime demonstration

## Windows Requirement

Python's zoneinfo module requires an available
IANA time-zone database.

If the database is unavailable on Windows, run:

pip install tzdata

## Conclusion

The program demonstrates date-time calculations,
time-zone conversions, optional values and
invoice overdue management.

safe None handling.


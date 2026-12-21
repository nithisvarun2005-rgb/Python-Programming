
# Day 16 - Set 1: Payment File Ingestion

## 1. Business Scenario

A payment operations team receives daily payment settlement CSV files.

Some records may contain invalid amounts, missing fields, or unsuccessful payment statuses.

The application processes valid records, records invalid records in an audit log, and generates an error summary without stopping the entire job.

## 2. Technologies Used

- Python 3
- CSV module
- Collections Counter
- Exception Handling
- Custom Exceptions
- Context Managers
- List and Dictionary Comprehensions

## 3. Project Files

| File | Description |
|---|---|
| payment_ingestion.py | Main payment processing program |
| payments.csv | Input payment records |
| audit.log | Processing activity log |
| error_summary.txt | Generated error report |

## 4. Exception Hierarchy

PaymentError
    |
    |-- ValidationError
    |       |
    |       |-- InvalidAmountError
    |
    |-- ReconciliationError

## 5. Concepts Implemented

### Custom Exceptions

Created PaymentError, ValidationError, ReconciliationError and InvalidAmountError.

### Exception Chaining

Used raise from to preserve the original ValueError when an invalid amount is encountered.

### Context Manager

Created a custom AuditLogger class using __enter__() and __exit__() to guarantee that the audit file is closed.

### Exception Handling

Handled ValueError, KeyError and custom exceptions using specific except blocks.

### Comprehensions

Used comprehensions to calculate payment totals and process error information.

### Counter

Used Counter to count failures by exception type.

## 6. Execution Steps

1. Open the project in PyCharm.
2. Place payments.csv and payment_ingestion.py in the same folder.
3. Run payment_ingestion.py.
4. Check the console output.
5. Open audit.log to view processing activities.
6. Open error_summary.txt to view the generated report.

## 7. Expected Deliverables

- Python source code
- Input CSV file containing 200 payment records
- Audit log
- Error summary report

## 8. Conclusion

The Payment File Ingestion System processes settlement records without terminating the entire job when individual records contain errors.



# Day 16 - Set 2: Server Log Analytics

## 1. Business Scenario

An operations team analyses application logs to understand error trends, identify problematic services, and monitor response times.

The application reads log files, processes valid records, reports malformed records, and generates analytics without terminating the entire process.

## 2. Technologies Used

- Python 3
- datetime
- itertools
- collections.defaultdict
- functools.reduce
- Generator functions
- List and dictionary comprehensions
- tracemalloc
- time

## 3. Project Files

| File | Description |
|---|---|
| server_log_analytics.py | Main analytics program |
| application.log | Sample server log records |
| README.md | Project documentation |

## 4. Concepts Implemented

### Generator Functions

Used yield to read log records lazily rather than loading the entire file at once.

### Malformed Record Handling

Used exception handling inside the generator to identify invalid log records and continue processing.

### itertools.groupby()

Grouped error records based on their hour.

### itertools.chain()

Combined ERROR and CRITICAL records.

### itertools.islice()

Retrieved the first 10 error records.

### defaultdict(list)

Grouped errors by application service.

### Dictionary Comprehension

Calculated average response time for each service.

### functools.reduce()

Calculated maximum response time and compared the result with Python's built-in max().

### Performance and Memory Comparison

Compared a comprehension-based implementation with an explicit loop using 100,000 records.

Used time.perf_counter() to measure execution time and tracemalloc to measure peak memory usage.

## 5. Execution Steps

1. Open the project in PyCharm.
2. Keep server_log_analytics.py and application.log in the same folder.
3. Run server_log_analytics.py.
4. Check the console output.
5. Observe malformed record handling.
6. Review hourly error counts and service-wise statistics.
7. Observe the performance and memory comparison.

## 6. Expected Deliverables

- Python source code
- Sample application log file
- Error count per hour
- First 10 error records
- Errors grouped by service
- Average response time per service
- Maximum response-time comparison
- Performance comparison note

## 7. Conclusion

The Server Log Analytics application demonstrates efficient log processing using generators, itertools, defaultdict, comprehensions and reduce.

It also shows how malformed records can be handled without stopping the complete log-processing pipeline.



# Day 16 - Set 3: Sales Analytics and SQL Reconciliation

## 1. Business Scenario

A retail analyst wants to analyse sales data using Python and verify that the results match the SQL Server sales report.

The application calculates revenue, identifies top customers, analyses monthly sales, identifies repeat customers, and groups revenue by region and city.

It also handles data-quality errors without stopping the complete processing pipeline.

## 2. Technologies Used

- Python 3
- SQL Server
- CSV module
- Collections Counter
- Collections defaultdict
- itertools.groupby
- statistics.mean
- Dictionary and list comprehensions
- Custom exceptions

## 3. Project Files

| File | Description |
|---|---|
| sales_analytics.py | Python sales analytics program |
| sales.csv | Input sales records |
| python_results.txt | Generated Python analytics report |
| sql_comparison.txt | Python and SQL reconciliation report |
| sales_analytics_queries.sql | SQL Server analytics queries |
| README.md | Project documentation |

## 4. Analytics Implemented

1. Revenue per category
2. Top 5 customers by revenue
3. High-value and low-value order partitioning
4. Month-wise sales
5. Repeat customer identification
6. Average basket order value
7. Multi-level region and city grouping

## 5. Data Quality Handling

Created a custom DataQualityError exception.

Order 121 contains a missing price.

The program:
- Identifies the missing price.
- Raises DataQualityError.
- Records the rejected row.
- Continues processing valid records.

## 6. Python Concepts Implemented

### Counter

Used to count customer orders and calculate customer revenue.

### Generator Expressions

Used to process sales data without creating unnecessary intermediate collections.

### itertools.groupby()

Used to group sales by month.

### statistics.mean()

Used to calculate the average basket order value.

### Nested Dictionary Comprehensions

Used to organize sales by region and city.

### defaultdict

Used for multi-level sales grouping.

### Custom Exceptions

Used to handle missing and invalid sales prices.

## 7. SQL Server Reconciliation

Created the Day16SalesDB database and Sales table.

Executed SQL queries for:
- Category-wise revenue
- Top 5 customers
- High-value and low-value orders
- Month-wise sales
- Repeat customers
- Average basket order value
- Region and city sales

The SQL queries and Python program use the same 24 valid records.

## 8. Execution Steps

### Python

1. Open the project in PyCharm.
2. Keep sales.csv and sales_analytics.py in the same folder.
3. Run sales_analytics.py.
4. Review the console results.
5. Open python_results.txt.

### SQL Server

1. Open SQL Server Management Studio.
2. Execute the database creation script.
3. Execute the INSERT statements.
4. Execute sales_analytics_queries.sql.
5. Compare SQL results with python_results.txt.

## 9. Reconciliation Result

Python and SQL Server produce matching results when both use the same valid records and calculation rules.

Total valid orders: 24

Total revenue: Rs. 272200.00

Rejected records: 1

## 10. Conclusion

The Sales Analytics and SQL Reconciliation application demonstrates Python data processing, functional programming concepts, custom exception handling, grouping, aggregation, and SQL Server reconciliation.

It confirms that Python can produce results consistent with SQL Server when both systems apply identical business rules.


It demonstrates exception handling, custom exceptions, context managers, comprehensions and Counter.


# Day 17 – Threads and Database Connectivity

## Project Overview

This repository contains three Python assignments developed as part of the Hexaware Day 17 training program.

The assignments demonstrate Python database connectivity, SQL Server transactions, MongoDB operations, multithreading, synchronization, concurrent execution, and producer-consumer architecture.

### Assignments Included

1. Set 1 – Order Service Persistence Layer
2. Set 2 – Bank Transfer Service with Concurrency
3. Set 3 – Learner Feedback Management System

---

# Set 1 – Order Service Persistence Layer

## 1. Business Scenario

An e-commerce platform requires an order management system that supports creating, reading, updating, and deleting orders in SQL Server.

The application also places orders through stored procedures and demonstrates parameterized queries, database connectivity, and concurrent order processing.

## 2. Technologies Used

- Python
- SQL Server
- PyODBC
- ThreadPoolExecutor
- Stored Procedures
- SQL Views
- Context Managers

## 3. Project Structure

```text
Set_1_Order_Service/
│
├── database/
│   └── order_service.sql
│
├── dao/
│   └── order_dao.py
│
├── util/
│   └── db_connection.py
│
├── main.py
├── README.md
└── output.txt
```

## 4. Features Implemented

- Create orders
- Retrieve orders by ID
- Update order status
- Delete orders
- Display all orders
- Place orders using stored procedures
- Parameterized SQL queries
- SQL injection demonstration
- Fetchone, fetchmany, and fetchall
- Context manager for database connections
- Concurrent order processing using ThreadPoolExecutor

## 5. Database Components

**Database:** `Day17OrderDB`

- Products table
- Orders table
- `usp_PlaceOrder` stored procedure
- `vw_OrderSummary` view

## 6. Key Concepts

- SQL Server database connectivity using PyODBC
- Parameterized queries for secure database operations
- Transactions and rollback
- Stored procedure execution
- ThreadPoolExecutor for concurrent order processing

---

# Set 2 – Bank Transfer Service with Concurrency

## 1. Business Scenario

A banking application must process money transfers between accounts while maintaining data consistency.

The application demonstrates race conditions, thread synchronization, database transactions, stored procedures, and producer-consumer communication.

## 2. Technologies Used

- Python
- SQL Server
- PyODBC
- threading
- threading.Lock
- queue.Queue
- ThreadPoolExecutor
- ProcessPoolExecutor
- Decimal

## 3. Project Structure

```text
Set_2_Bank_Transfer/
│
├── database/
│   └── bank_transfer.sql
│
├── dao/
│   └── transfer_dao.py
│
├── util/
│   └── db_connection.py
│
├── main.py
├── README.md
└── output.txt
```

## 4. Features Implemented

- Demonstration of race conditions
- Thread synchronization using Lock
- Shared balance management
- ThreadPoolExecutor and ProcessPoolExecutor comparison
- I/O-bound and CPU-bound task demonstration
- Bank transfers using SQL transactions
- Stored procedure-based transfers
- Transaction commit and rollback
- Transfer history management
- Producer-consumer implementation using Queue
- Concurrent transfer request submission

## 5. Database Components

**Database:** `Day17BankDB`

- Accounts table
- TransferHistory table
- `usp_TransferMoney` stored procedure

## 6. Key Concepts

- Race conditions and synchronization
- Global Interpreter Lock (GIL)
- Threading versus multiprocessing
- Database transaction management
- SQL Server rollback and commit
- Producer-consumer architecture
- Queue-based task processing

---

# Set 3 – Learner Feedback Management System

## 1. Business Scenario

A learning platform requires a system to maintain learner enrolment and course progress information while collecting learner feedback and activity logs.

SQL Server is used for structured learner information, while MongoDB stores flexible feedback documents and activity records.

## 2. Technologies Used

- Python
- SQL Server
- MongoDB
- PyODBC
- PyMongo
- ThreadPoolExecutor
- threading
- MongoDB Indexes

## 3. Project Structure

```text
Set_3_Learner_Feedback/
│
├── database/
│   └── learner_feedback.sql
│
├── dao/
│   └── learner_dao.py
│
├── repository/
│   └── feedback_repository.py
│
├── util/
│   └── db_connection.py
│
├── main.py
├── README.md
└── output.txt
```

## 4. Features Implemented

### SQL Server Operations

- Add learner
- Retrieve learner by ID
- Display all learners
- Update learner details
- Delete learner
- Add course enrolment
- Update course progress
- Retrieve learner progress

### MongoDB Operations

- Insert feedback
- Retrieve feedback
- Update feedback
- Delete feedback
- Filter feedback by rating
- Filter feedback by learner ID
- Projection of selected fields
- Unique index creation
- TTL index creation
- Activity logging

### Database Integration and Concurrency

- Combine SQL Server and MongoDB information
- Retry handling for temporary MongoDB connection failures
- Database connection timeout configuration
- Concurrent processing of 50 learner lookup tasks using ThreadPoolExecutor

## 5. Database Components

**SQL Server Database:** `Day17LearnerDB`

- Learners table
- Enrolments table
- `vw_LearnerProgress` view

**MongoDB Database:** `Day17LearnerDB`

- feedback collection
- activity_logs collection

## 6. Key Concepts

- Relational and NoSQL database integration
- MongoDB CRUD operations
- Filtering and projection
- Unique indexes
- TTL indexes
- Retry and timeout handling
- Concurrent database operations
- ThreadPoolExecutor

---

# Common Installation and Execution

## 1. Prerequisites

Install the following:

- Python 3.12
- Microsoft SQL Server
- SQL Server Management Studio
- ODBC Driver 18 for SQL Server
- MongoDB Server and MongoDB Compass (required for Set 3)

## 2. Install Python Dependencies

```bash
pip install pyodbc pymongo
```

## 3. Database Setup

Execute the corresponding SQL scripts using SQL Server Management Studio:

| Assignment | SQL Script | Database |
|---|---|---|
| Set 1 | order_service.sql | Day17OrderDB |
| Set 2 | bank_transfer.sql | Day17BankDB |
| Set 3 | learner_feedback.sql | Day17LearnerDB |

Start MongoDB before executing Set 3.

## 4. Execute Each Assignment

Navigate to the respective assignment folder and execute:

**Set 1**

```bash
python main.py
```

**Set 2**

```bash
python main.py
```

**Set 3**

```bash
python main.py
```

---

# Learning Outcomes

By completing these three assignments, the following concepts were implemented:

1. Python database connectivity using PyODBC and PyMongo.
2. SQL Server CRUD operations and parameterized queries.
3. Stored procedures, SQL views, and transaction management.
4. Context managers for database connection handling.
5. Race condition identification and thread synchronization.
6. ThreadPoolExecutor and ProcessPoolExecutor.
7. Producer-consumer architecture using Queue.
8. MongoDB CRUD, filtering, projection, and indexing.
9. TTL indexes and retry handling.
10. Integration of relational and NoSQL databases.
11. Concurrent processing of database operations.

# Conclusion

The three Day 17 assignments provide practical experience in Python database connectivity, SQL Server and MongoDB integration, transaction management, multithreading, synchronization, and concurrent processing.

Each assignment demonstrates a different real-world application scenario: e-commerce order management, secure banking transactions, and learner feedback management.

These implementations strengthen understanding of Python programming, database operations, and concurrency concepts used in enterprise applications.

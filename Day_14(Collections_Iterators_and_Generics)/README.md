# Set 1 – Support Ticket Queue

## Business Scenario

A service desk receives tickets with priority
and creation time. It must remove duplicate
tickets raised by the same user.

## Concepts Covered

1. Duplicate Removal
   - Dictionary
   - Same user and summary
   - Keep earliest ticket

2. Sorting
   - sorted()
   - Key function
   - operator.attrgetter()
   - Multiple sorting conditions

3. Priority Queue
   - heapq
   - heappush()
   - heappop()
   - Priority handling
   - Tie breaking

4. Collections
   - Counter
   - defaultdict

5. Custom Iterator
   - __iter__()
   - __next__()
   - StopIteration
   - Unresolved ticket filtering

## Execution

python support_ticket_queue.py

## Sample Data

The program contains 30 sample tickets.

## Expected Output

- Original ticket list
- Duplicate removal
- Sorted ticket list
- Priority queue processing
- Tickets per category
- Tickets per user
- Unresolved tickets

## Conclusion

The program demonstrates Python collections,
sorting, heap-based priority queues and



# Set 2 – Retail Inventory Manager

## Business Scenario

A retailer maintains stock by SKU and needs fast
lookups, ordering and reorder alerts.

## Concepts Covered

1. Dictionary
   - SKU-based inventory
   - Add products
   - Update stock
   - Remove products
   - Low-stock listing

2. Sorting
   - sorted()
   - Tuple key
   - Category sorting
   - Stock descending
   - Product name sorting

3. Total Ordering
   - functools.total_ordering
   - __eq__()
   - __lt__()
   - Comparison operators

4. Deque
   - collections.deque
   - maxlen=10
   - Recent stock activity

5. Generic Repository
   - TypeVar
   - Generic[T]
   - Repository[Product]
   - Repository[Supplier]

6. Integer Caching
   - ==
   - is
   - Value comparison
   - Object identity

## Execution

python retail_inventory_manager.py

## Collection Selection

| Requirement | Collection |
|---|---|
| Inventory storage | dict |
| Recent activity | deque |
| Generic storage | dict |
| Product ordering | sorted() |

## Expected Output

- Product insertion
- Dictionary lookup
- Stock update
- Product removal
- Low-stock alerts
- Sorted inventory
- Recent activity log
- Generic Product repository
- Generic Supplier repository
- Total ordering demonstration
- Integer caching demonstration

## Conclusion

The program demonstrates Python dictionaries,
sorting, deque, generic repositories and
total ordering.



# Set 3 – Course Waitlist

## Business Scenario

A training provider has limited seats per course
and must manage a waitlist fairly.

Learners are registered in first-come-first-served
order.

## Concepts Covered

1. Set
   - Duplicate registration removal
   - Unique learner identification
   - Hashing
   - Equality

2. Sorting
   - sorted()
   - Key function
   - Course sorting
   - Score descending
   - Name sorting

3. Total Ordering
   - functools.total_ordering
   - __eq__()
   - __lt__()
   - Comparison-based sorting

4. Generator
   - yield
   - Lazy evaluation
   - Batch processing
   - Generator-based iteration

5. Frozenset
   - Immutable set
   - Mandatory prerequisites
   - issubset()
   - Set difference
   - Set intersection
   - Set union

## Execution

python course_waitlist.py

## Sample Data

The program contains 12 registrations,
including duplicate registrations.

## Expected Output

- Mandatory prerequisite courses
- Original registrations
- Duplicate removal
- Number of duplicates removed
- First-come-first-served waitlist
- Final sorted roster
- Total ordering comparison
- Generator-based batch output
- Learner eligibility checking
- Frozenset and set operations

## Conclusion

The program demonstrates Python sets,
sorting, total ordering, generators and
immutable prerequisite collections.



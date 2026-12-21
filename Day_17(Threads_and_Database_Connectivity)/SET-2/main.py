import threading
import time
import queue

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor
)

from dao.transfer_dao import TransferDAO


# INITIALIZATION

dao = TransferDAO()

balance = 10000

balance_lock = threading.Lock()


# ==========================================
# 1. DEPOSIT WITHOUT LOCK
# ==========================================

def deposit_without_lock():

    global balance

    for i in range(10000):

        current_balance = balance

        current_balance += 1

        balance = current_balance


# ==========================================
# 2. DEPOSIT WITH LOCK
# ==========================================

def deposit_with_lock():

    global balance

    for i in range(10000):

        with balance_lock:

            balance += 1


# ==========================================
# 3. RACE CONDITION DEMONSTRATION
# ==========================================

def demonstrate_race_condition():

    global balance

    balance = 10000

    print("\n========== WITHOUT LOCK ==========")

    with ThreadPoolExecutor(max_workers=10) as executor:

        futures = []

        for i in range(10):

            futures.append(
                executor.submit(deposit_without_lock)
            )

        for future in futures:
            future.result()

    print("Initial Balance:", 10000)
    print("Expected Balance:", 110000)
    print("Actual Balance:", balance)

    if balance == 110000:
        print("All updates were reflected in this run.")
    else:
        print("Race condition detected. Updates were lost.")


# ==========================================
# 4. THREAD-SAFE BALANCE UPDATE
# ==========================================

def demonstrate_lock():

    global balance

    balance = 10000

    print("\n========== WITH LOCK ==========")

    with ThreadPoolExecutor(max_workers=10) as executor:

        futures = []

        for i in range(10):

            futures.append(
                executor.submit(deposit_with_lock)
            )

        for future in futures:
            future.result()

    print("Initial Balance:", 10000)
    print("Expected Balance:", 110000)
    print("Actual Balance:", balance)

    if balance == 110000:
        print("Thread safety maintained successfully.")


# ==========================================
# 5. CPU-BOUND TASK
# ==========================================

def cpu_task(number):

    total = 0

    for i in range(1, number):

        total += i * i

    return total


# ==========================================
# 6. I/O-BOUND TASK
# ==========================================

def io_task(number):

    time.sleep(1)

    return f"I/O Task {number} completed."


# ==========================================
# 7. THREADPOOL EXECUTOR
# ==========================================

def execute_using_threads():

    print("\n========== THREADPOOL EXECUTOR ==========")

    start_time = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        results = list(
            executor.map(cpu_task, [2000000] * 4)
        )

    end_time = time.perf_counter()

    print("CPU Task Results:", results)

    print(
        "Thread Execution Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


# ==========================================
# 8. PROCESSPOOL EXECUTOR
# ==========================================

def execute_using_processes():

    print("\n========== PROCESSPOOL EXECUTOR ==========")

    start_time = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = list(
            executor.map(cpu_task, [2000000] * 4)
        )

    end_time = time.perf_counter()

    print("CPU Task Results:", results)

    print(
        "Process Execution Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


# ==========================================
# 9. I/O-BOUND THREADING
# ==========================================

def demonstrate_io_threads():

    print("\n========== I/O-BOUND THREADING ==========")

    start_time = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        results = list(
            executor.map(io_task, range(1, 5))
        )

    end_time = time.perf_counter()

    for result in results:
        print(result)

    print(
        "Total Execution Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


# ==========================================
# 10. EXECUTION TIME COMPARISON
# ==========================================

def demonstrate_execution_comparison():

    print("\n========== CPU-BOUND COMPARISON ==========")

    execute_using_threads()

    execute_using_processes()

    print("\n========== I/O-BOUND COMPARISON ==========")

    demonstrate_io_threads()


# ==========================================
# 11. TRANSFER MONEY USING PYODBC
# ==========================================

def perform_transfer():

    print("\n========== BANK TRANSFER ==========")

    from_account = int(input("Enter sender account ID: "))

    to_account = int(input("Enter receiver account ID: "))

    amount = float(input("Enter transfer amount: "))

    try:

        dao.transfer_money(
            from_account,
            to_account,
            amount
        )

    except Exception as e:

        print("Transfer Failed:", e)


# ==========================================
# 12. TRANSFER USING STORED PROCEDURE
# ==========================================

def perform_stored_procedure_transfer():

    print("\n========== STORED PROCEDURE TRANSFER ==========")

    from_account = int(input("Enter sender account ID: "))

    to_account = int(input("Enter receiver account ID: "))

    amount = float(input("Enter transfer amount: "))

    try:

        dao.transfer_using_procedure(
            from_account,
            to_account,
            amount
        )

    except Exception as e:

        print("Stored Procedure Transfer Failed:", e)


# ==========================================
# 13. DISPLAY ALL ACCOUNTS
# ==========================================

def display_accounts():

    print("\n========== ACCOUNT DETAILS ==========")

    accounts = dao.get_all_accounts()

    for account in accounts:
        print(account)


# ==========================================
# 14. DISPLAY TRANSFER HISTORY
# ==========================================

def display_transfer_history():

    print("\n========== TRANSFER HISTORY ==========")

    records = dao.get_transfer_history()

    if records:

        for record in records:
            print(record)

    else:

        print("No transfer history found.")


# ==========================================
# 15. PRODUCER FUNCTION
# ==========================================

def transfer_producer(
    transfer_queue,
    from_account,
    to_account,
    amount
):

    request = (
        from_account,
        to_account,
        amount
    )

    transfer_queue.put(request)

    print(
        f"Producer submitted transfer: "
        f"{from_account} -> {to_account}, Amount: {amount}"
    )


# ==========================================
# 16. WORKER FUNCTION
# ==========================================

def transfer_worker(transfer_queue, results):

    while True:

        request = transfer_queue.get()

        try:

            if request is None:
                break

            from_account, to_account, amount = request

            try:

                dao.transfer_money(
                    from_account,
                    to_account,
                    amount
                )

                results.append(
                    f"SUCCESS: {from_account} -> {to_account}"
                )

            except Exception as e:

                results.append(
                    f"FAILED: {from_account} -> {to_account}: {e}"
                )

        finally:

            transfer_queue.task_done()


# ==========================================
# 17. PRODUCER-CONSUMER DEMONSTRATION
# ==========================================

def demonstrate_producer_consumer():

    print("\n========== PRODUCER-CONSUMER ==========")

    transfer_queue = queue.Queue()

    results = []

    count = int(input("Enter number of transfer requests: "))

    if count <= 0:
        print("Enter a valid number of requests.")
        return

    # Start database worker thread

    worker = threading.Thread(
        target=transfer_worker,
        args=(transfer_queue, results)
    )

    worker.start()

    # Start producer threads

    producers = []

    for i in range(count):

        print(f"\nTransfer Request {i + 1}")

        from_account = int(input("Sender Account ID: "))

        to_account = int(input("Receiver Account ID: "))

        amount = float(input("Amount: "))

        producer = threading.Thread(
            target=transfer_producer,
            args=(
                transfer_queue,
                from_account,
                to_account,
                amount
            )
        )

        producers.append(producer)

        producer.start()

    # Wait for all producers

    for producer in producers:
        producer.join()

    # Send termination signal to worker

    transfer_queue.put(None)

    # Wait until all queued requests are processed

    transfer_queue.join()

    worker.join()

    print("\n========== QUEUE PROCESSING RESULTS ==========")

    for result in results:
        print(result)

    print("All transfer requests processed.")


# ==========================================
# 18. MAIN MENU
# ==========================================

def main():

    while True:

        print("\n========== BANK TRANSFER MANAGEMENT SYSTEM ==========")

        print("1. Demonstrate Race Condition")
        print("2. Demonstrate Thread Safety Using Lock")
        print("3. ThreadPoolExecutor vs ProcessPoolExecutor")
        print("4. Transfer Money Using Transaction")
        print("5. Transfer Money Using Stored Procedure")
        print("6. Display All Accounts")
        print("7. Display Transfer History")
        print("8. Producer-Consumer Using Queue")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                demonstrate_race_condition()

            elif choice == "2":

                demonstrate_lock()

            elif choice == "3":

                demonstrate_execution_comparison()

            elif choice == "4":

                perform_transfer()

            elif choice == "5":

                perform_stored_procedure_transfer()

            elif choice == "6":

                display_accounts()

            elif choice == "7":

                display_transfer_history()

            elif choice == "8":

                demonstrate_producer_consumer()

            elif choice == "0":

                print("Exiting Bank Transfer Management System.")

                break

            else:

                print("Invalid choice. Please try again.")

        except ValueError as e:

            print("Invalid Input:", e)

        except Exception as e:

            print("Operation Failed:", e)


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    main()


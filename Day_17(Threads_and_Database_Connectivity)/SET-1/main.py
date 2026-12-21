from concurrent.futures import ThreadPoolExecutor
from dao.order_dao import OrderDAO


dao = OrderDAO()


def create_order():

    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))

    dao.create_order(product_id, quantity)


def get_order():

    order_id = int(input("Enter Order ID: "))

    result = dao.get_order_by_id(order_id)

    if result:
        print("Order Details:", result)
    else:
        print("Order not found.")


def update_order():

    order_id = int(input("Enter Order ID: "))
    status = input("Enter New Status: ")

    dao.update_order_status(order_id, status)


def delete_order():

    order_id = int(input("Enter Order ID: "))

    dao.delete_order(order_id)


def list_orders():

    orders = dao.list_orders()

    if orders:
        for order in orders:
            print(order)
    else:
        print("No orders found.")


def place_order_procedure():

    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))

    dao.place_order(product_id, quantity)


def demonstrate_sql_injection():

    print("\nSQL Injection Demonstration")

    malicious_input = input(
        "Enter order ID or test input (1 OR 1=1): "
    )

    print("\nUnsafe Query Result:")

    try:
        result = dao.sql_injection_demo(malicious_input)

        for row in result:
            print(row)

        if not result:
            print("No records found.")

    except Exception as e:
        print("Unsafe query failed:", e)

    print("\nParameterized Query Result:")

    try:
        result = dao.parameterized_query_demo(malicious_input)

        for row in result:
            print(row)

        if not result:
            print("No records found.")

    except Exception as e:
        print("Parameterized query rejected invalid input:", e)


def view_fetchone():

    result = dao.get_order_summary_one()

    print("\nFetchone Result:")
    print(result)


def view_fetchmany():

    count = int(input("Enter number of records: "))

    result = dao.get_order_summary_many(count)

    print("\nFetchmany Result:")

    for row in result:
        print(row)


def view_fetchall():

    result = dao.get_order_summary_all()

    print("\nFetchall Result:")

    for row in result:
        print(row)


def concurrent_order_task(order_number):

    order_dao = OrderDAO()

    try:
        order_dao.place_order(2, 1)

        return f"Order {order_number}: Successful"

    except Exception as e:

        return f"Order {order_number}: Failed - {e}"


def place_concurrent_orders():

    print("\nPlacing 20 orders concurrently...")

    with ThreadPoolExecutor(max_workers=5) as executor:

        results = executor.map(
            concurrent_order_task,
            range(1, 21)
        )

        for result in results:
            print(result)

    print("\nConcurrent processing completed.")


def main():

    while True:

        print("\n========== ORDER MANAGEMENT SYSTEM ==========")

        print("1. Create Order")
        print("2. Get Order By ID")
        print("3. Update Order Status")
        print("4. Delete Order")
        print("5. List All Orders")
        print("6. Place Order Using Stored Procedure")
        print("7. Demonstrate SQL Injection")
        print("8. View - fetchone()")
        print("9. View - fetchmany()")
        print("10. View - fetchall()")
        print("11. Place 20 Orders Concurrently")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":
                create_order()

            elif choice == "2":
                get_order()

            elif choice == "3":
                update_order()

            elif choice == "4":
                delete_order()

            elif choice == "5":
                list_orders()

            elif choice == "6":
                place_order_procedure()

            elif choice == "7":
                demonstrate_sql_injection()

            elif choice == "8":
                view_fetchone()

            elif choice == "9":
                view_fetchmany()

            elif choice == "10":
                view_fetchall()

            elif choice == "11":
                place_concurrent_orders()

            elif choice == "0":
                print("Exiting Order Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print("Invalid Input:", e)

        except Exception as e:
            print("Operation Failed:", e)


if __name__ == "__main__":
    main()


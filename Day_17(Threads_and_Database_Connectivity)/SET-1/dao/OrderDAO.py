from util.db_connection import DBConnectionManager


class OrderDAO:

    # 1. CREATE ORDER
    def create_order(self, product_id, quantity):

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            # Lock product row while checking stock
            cursor.execute(
                """
                SELECT price, stock
                FROM Products WITH (UPDLOCK, HOLDLOCK)
                WHERE product_id = ?
                """,
                product_id
            )

            product = cursor.fetchone()

            if product is None:
                raise ValueError("Product not found.")

            price, stock = product

            if stock < quantity:
                raise ValueError("Insufficient stock.")

            # Reduce stock
            cursor.execute(
                """
                UPDATE Products
                SET stock = stock - ?
                WHERE product_id = ?
                """,
                quantity,
                product_id
            )

            # Insert order
            cursor.execute(
                """
                INSERT INTO Orders
                (product_id, quantity, total_amount, status)
                VALUES (?, ?, ?, 'PLACED')
                """,
                product_id,
                quantity,
                price * quantity
            )

            print("Order created successfully.")

    # 2. GET ORDER BY ID
    def get_order_by_id(self, order_id):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT *
                FROM Orders
                WHERE order_id = ?
                """,
                order_id
            )

            return cursor.fetchone()

    # 3. UPDATE ORDER STATUS
    def update_order_status(self, order_id, status):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE Orders
                SET status = ?
                WHERE order_id = ?
                """,
                status,
                order_id
            )

            if cursor.rowcount == 0:
                raise ValueError("Order not found.")

            print("Order status updated successfully.")

    # 4. DELETE ORDER
    def delete_order(self, order_id):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                DELETE FROM Orders
                WHERE order_id = ?
                """,
                order_id
            )

            if cursor.rowcount == 0:
                raise ValueError("Order not found.")

            print("Order deleted successfully.")

    # 5. LIST ALL ORDERS
    def list_orders(self):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM Orders"
            )

            return cursor.fetchall()

    # 6. PLACE ORDER USING STORED PROCEDURE
    def place_order(self, product_id, quantity):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                "EXEC usp_PlaceOrder ?, ?",
                product_id,
                quantity
            )

            result = cursor.fetchone()

            if result:
                print(result[0])

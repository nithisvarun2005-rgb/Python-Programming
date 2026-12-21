from util.db_connection import DBConnectionManager


class OrderDAO:

    def create_order(self, product_id, quantity):

        query = """
            INSERT INTO Orders
            (product_id, quantity, total_amount, status)
            SELECT product_id, ?, price * ?, 'PLACED'
            FROM Products
            WHERE product_id = ?
              AND stock >= ?
        """

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                quantity,
                quantity,
                product_id,
                quantity
            )

            if cursor.rowcount == 0:
                raise ValueError(
                    "Product not found or insufficient stock."
                )

            cursor.execute(
                """
                UPDATE Products
                SET stock = stock - ?
                WHERE product_id = ?
                """,
                quantity,
                product_id
            )

            print("Order created successfully.")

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

    def list_orders(self):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM Orders"
            )

            return cursor.fetchall()


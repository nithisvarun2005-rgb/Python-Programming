from decimal import Decimal
from util.db_connection import DBConnectionManager


class TransferDAO:

    # 1. TRANSFER MONEY USING PYODBC TRANSACTION

    def transfer_money(self, from_account, to_account, amount):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Transfer amount must be greater than zero.")

        if from_account == to_account:
            raise ValueError(
                "Source and destination accounts cannot be the same."
            )

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            # Check and debit sender account
            cursor.execute(
                """
                UPDATE Accounts
                SET balance = balance - ?
                WHERE account_id = ?
                  AND balance >= ?
                """,
                amount,
                from_account,
                amount
            )

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT account_id FROM Accounts WHERE account_id = ?",
                    from_account
                )

                if cursor.fetchone() is None:
                    raise ValueError("Source account not found.")

                raise ValueError("Insufficient balance.")

            # Credit receiver account
            cursor.execute(
                """
                UPDATE Accounts
                SET balance = balance + ?
                WHERE account_id = ?
                """,
                amount,
                to_account
            )

            if cursor.rowcount == 0:
                raise ValueError("Destination account not found.")

            # Insert transfer history
            cursor.execute(
                """
                INSERT INTO TransferHistory
                (from_account, to_account, amount, status)
                VALUES (?, ?, ?, 'SUCCESS')
                """,
                from_account,
                to_account,
                amount
            )

            print("Transfer completed successfully.")

    # 2. GET ACCOUNT BY ID

    def get_account(self, account_id):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT account_id, account_holder, balance
                FROM Accounts
                WHERE account_id = ?
                """,
                account_id
            )

            return cursor.fetchone()

    # 3. GET ACCOUNT BALANCE

    def get_balance(self, account_id):

        account = self.get_account(account_id)

        if account is None:
            raise ValueError("Account not found.")

        return account[2]

    # 4. DISPLAY ALL ACCOUNTS

    def get_all_accounts(self):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT account_id, account_holder, balance
                FROM Accounts
                ORDER BY account_id
                """
            )

            return cursor.fetchall()

    # 5. GET TRANSFER HISTORY

    def get_transfer_history(self):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT transfer_id, from_account,
                       to_account, amount,
                       transfer_date, status
                FROM TransferHistory
                ORDER BY transfer_id
                """
            )

            return cursor.fetchall()

    # 6. TRANSFER USING STORED PROCEDURE WITH OUTPUT PARAMETER

    def transfer_using_procedure(
        self, from_account, to_account, amount
    ):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Transfer amount must be greater than zero.")

        if from_account == to_account:
            raise ValueError(
                "Source and destination accounts cannot be the same."
            )

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                DECLARE @result VARCHAR(100);

                EXEC usp_TransferMoney
                    @from_account = ?,
                    @to_account = ?,
                    @amount = ?,
                    @status = @result OUTPUT;

                SELECT @result;
                """,
                from_account,
                to_account,
                amount
            )

            result = cursor.fetchone()

            status = result[0] if result else "No status returned."

            if status != "Transfer completed successfully.":
                raise RuntimeError(status)

            print(status)

            return status

    # 7. DISPLAY ACCOUNT STATEMENT

    def get_account_statement(self, account_id):

        with DBConnectionManager() as connection:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT transfer_id, from_account,
                       to_account, amount,
                       transfer_date, status
                FROM TransferHistory
                WHERE from_account = ?
                   OR to_account = ?
                ORDER BY transfer_id
                """,
                account_id,
                account_id
            )

            return cursor.fetchall()

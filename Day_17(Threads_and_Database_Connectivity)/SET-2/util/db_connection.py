import pyodbc


class DBConnection:

    CONNECTION_STRING = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=Day17BankDB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    @staticmethod
    def get_connection():

        try:
            connection = pyodbc.connect(
                DBConnection.CONNECTION_STRING,
                timeout=10
            )

            return connection

        except pyodbc.Error as e:
            raise ConnectionError(
                "Unable to connect to SQL Server."
            ) from e


class DBConnectionManager:

    def __init__(self):
        self.connection = None

    def __enter__(self):

        self.connection = DBConnection.get_connection()

        return self.connection

    def __exit__(self, exc_type, exc_value, traceback):

        if self.connection:

            try:

                if exc_type is None:
                    self.connection.commit()

                else:
                    self.connection.rollback()

            finally:
                self.connection.close()

        return False

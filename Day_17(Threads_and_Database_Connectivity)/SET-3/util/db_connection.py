import pyodbc
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class DBConnection:

    SQL_CONNECTION_STRING = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=Day17LearnerDB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    MONGO_CONNECTION_STRING = "mongodb://localhost:27017/"
    MONGO_DATABASE = "Day17LearnerDB"

    @staticmethod
    def get_sql_connection():

        try:
            connection = pyodbc.connect(
                DBConnection.SQL_CONNECTION_STRING,
                timeout=10
            )
            return connection

        except pyodbc.Error as e:
            raise ConnectionError(
                "Unable to connect to SQL Server."
            ) from e

    @staticmethod
    def get_mongo_connection():

        try:
            client = MongoClient(
                DBConnection.MONGO_CONNECTION_STRING,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
                socketTimeoutMS=10000
            )

            client.admin.command("ping")

            return client

        except PyMongoError as e:
            raise ConnectionError(
                "Unable to connect to MongoDB."
            ) from e


class SQLConnectionManager:

    def __init__(self):
        self.connection = None

    def __enter__(self):
        self.connection = DBConnection.get_sql_connection()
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

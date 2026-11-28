import pyodbc
from custom_exceptions import DatabaseOperationException


class DbConnector:
    """Creates ODBC connections and executes parameterized SQL commands."""

    def __init__(self, connection_string: str):
        self.connection_string = connection_string

    def open(self):
        try:
            connection = pyodbc.connect(self.connection_string)
            return connection
        except pyodbc.Error as exc:
            raise DatabaseOperationException(
                f"Could not connect to the database: {exc}"
            ) from exc

    def close(self, connection):
        if connection is not None:
            connection.close()

    def execute_non_query(self, sql: str, parameters=()):
        connection = None
        cursor = None
        try:
            connection = self.open()
            cursor = connection.cursor()
            cursor.execute(sql, parameters)
            connection.commit()
            return cursor.rowcount
        except pyodbc.Error as exc:
            if connection is not None:
                connection.rollback()
            raise DatabaseOperationException(
                f"Database command failed: {exc}"
            ) from exc
        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()

import pyodbc
from custom_exceptions import DatabaseOperationException
from transaction import Transaction, TransactionType


class TransactionRepository:
    def __init__(self, db_connector):
        self.db = db_connector

    def save(self, tx: Transaction):
        sql = """
            INSERT INTO Transactions (Id, AccountId, Amount, Type, Timestamp)
            VALUES (?, ?, ?, ?, ?)
        """
        # ODBC uses positional ? placeholders. Parameter order must match SQL order.
        self.db.execute_non_query(
            sql,
            (tx.id, tx.account_id, tx.amount, tx.type.value, tx.timestamp)
        )

    def get_by_account(self, account_id: str):
        sql = """
            SELECT Id, AccountId, Amount, Type, Timestamp
            FROM Transactions
            WHERE AccountId = ?
            ORDER BY Timestamp
        """
        connection = None
        cursor = None
        try:
            connection = self.db.open()
            cursor = connection.cursor()
            cursor.execute(sql, (account_id,))
            rows = cursor.fetchall()

            result = []
            for row in rows:
                result.append(
                    Transaction(
                        account_id=row.AccountId,
                        amount=row.Amount,
                        type=TransactionType(row.Type),
                        id=str(row.Id),
                        timestamp=row.Timestamp
                    )
                )
            return result
        except pyodbc.Error as exc:
            raise DatabaseOperationException(
                f"Could not retrieve transactions: {exc}"
            ) from exc
        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()

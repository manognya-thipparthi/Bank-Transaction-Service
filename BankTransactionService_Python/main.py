from decimal import Decimal
from account import Account
from db_connector import DbConnector
from transaction_repository import TransactionRepository
from bank_service import BankService
from custom_exceptions import (
    InsufficientFundsException,
    DatabaseOperationException,
    InvalidTransactionException,
)


def main():
    # Update these values to match your ODBC driver, server and database.
    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=BankDB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    try:
        db = DbConnector(connection_string)
        repository = TransactionRepository(db)
        account = Account("ACC101", Decimal("5000.00"))
        bank = BankService(account, repository)

        bank.deposit("1000.00")
        print("Deposit successful.")

        bank.withdraw("500.00")
        print("Withdrawal successful.")

        bank.transfer("ACC102", "1000.00")
        print("Transfer debit recorded successfully.")

        print("Final balance:", account.balance)

        history = repository.get_by_account(account.account_id)
        print(f"Transactions found: {len(history)}")

    except InvalidTransactionException as exc:
        print("Invalid transaction:", exc)
    except InsufficientFundsException as exc:
        print("Insufficient funds:", exc)
    except DatabaseOperationException as exc:
        print("Database operation failed:", exc)
    except Exception as exc:
        print("Unexpected error:", exc)


if __name__ == "__main__":
    main()

from decimal import Decimal
from custom_exceptions import InsufficientFundsException, InvalidTransactionException
from transaction import Transaction, TransactionType


class Account:
    def __init__(self, account_id: str, balance: Decimal):
        if not account_id:
            raise InvalidTransactionException("Account ID is required.")
        if balance < Decimal("0"):
            raise InvalidTransactionException("Opening balance cannot be negative.")

        self.account_id = account_id
        self.balance = Decimal(str(balance))

    def apply_transaction(self, tx: Transaction):
        if tx.amount <= Decimal("0"):
            raise InvalidTransactionException("Transaction amount must be positive.")

        if tx.type == TransactionType.DEPOSIT:
            self.balance += tx.amount
        elif tx.type in (TransactionType.WITHDRAWAL, TransactionType.TRANSFER):
            if self.balance < tx.amount:
                raise InsufficientFundsException("Insufficient account balance.")
            self.balance -= tx.amount
        else:
            raise InvalidTransactionException("Unsupported transaction type.")

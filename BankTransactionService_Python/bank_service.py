from decimal import Decimal, InvalidOperation
from custom_exceptions import InvalidTransactionException, InsufficientFundsException
from transaction import Transaction, TransactionType


class BankService:
    def __init__(self, account, repository):
        self.account = account
        self.repository = repository

    @staticmethod
    def _validate_amount(amount):
        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError, TypeError) as exc:
            raise InvalidTransactionException("Amount must be a valid number.") from exc

        if not amount.is_finite() or amount <= Decimal("0"):
            raise InvalidTransactionException("Amount must be greater than zero.")
        return amount

    def deposit(self, amount):
        amount = self._validate_amount(amount)
        tx = Transaction(self.account.account_id, amount, TransactionType.DEPOSIT)
        # Save first; change the in-memory balance only if persistence succeeds.
        self.repository.save(tx)
        self.account.apply_transaction(tx)
        return tx

    def withdraw(self, amount):
        amount = self._validate_amount(amount)
        if self.account.balance < amount:
            raise InsufficientFundsException("Insufficient balance for withdrawal.")

        tx = Transaction(self.account.account_id, amount, TransactionType.WITHDRAWAL)
        self.repository.save(tx)
        self.account.apply_transaction(tx)
        return tx

    def transfer(self, target_account_id, amount):
        amount = self._validate_amount(amount)
        if not target_account_id or not target_account_id.strip():
            raise InvalidTransactionException("Target account ID is required.")
        if target_account_id == self.account.account_id:
            raise InvalidTransactionException("Cannot transfer to the same account.")
        if self.account.balance < amount:
            raise InsufficientFundsException("Insufficient balance for transfer.")

        # This assignment records the debit against the source account.
        # A real transfer must also credit the target account and save both
        # sides atomically in one database transaction.
        tx = Transaction(self.account.account_id, amount, TransactionType.TRANSFER)
        self.repository.save(tx)
        self.account.apply_transaction(tx)
        return tx

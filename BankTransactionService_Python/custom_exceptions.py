class InsufficientFundsException(Exception):
    """Raised when an account does not have enough funds."""
    pass


class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass


class InvalidTransactionException(Exception):
    """Raised when transaction input violates a business rule."""
    pass

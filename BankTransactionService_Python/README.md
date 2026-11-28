# Bank Transaction Service with Robust Exception Handling

## Overview
A Python OOP assignment that models bank transactions, validates business rules,
stores transaction history in a SQL database through ODBC, and raises custom
exceptions for invalid transactions, insufficient funds, and database failures.

## Features
- Transaction model with UUID, account ID, Decimal amount, enum type and timestamp.
- Account balance updates for deposits, withdrawals and outgoing transfers.
- ODBC database connector using `pyodbc`.
- Parameterized SQL queries (`?` placeholders).
- Repository methods to save and retrieve transactions by account.
- Custom exception classes and resource cleanup.

## Project files
- `transaction.py` — transaction model and transaction type enum.
- `account.py` — account model and balance update logic.
- `custom_exceptions.py` — custom exception definitions.
- `db_connector.py` — ODBC connection and SQL execution.
- `transaction_repository.py` — database persistence and retrieval.
- `bank_service.py` — deposit, withdrawal and transfer business logic.
- `main.py` — example application entry point.
- `database.sql` — SQL Server table definition.

## Setup
1. Install Python 3.10 or later.
2. Install the dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Install a compatible Microsoft SQL Server ODBC driver and configure SQL Server.
4. Create a database named `BankDB`.
5. Run `database.sql` in that database.
6. Edit the connection string in `main.py` to match your server, driver and authentication.
7. Run:
   ```bash
   python main.py
   ```

## Example
Starting balance: 5000.00
- Deposit 1000.00 -> 6000.00
- Withdraw 500.00 -> 5500.00
- Transfer 1000.00 -> 4500.00

The sample transfer records and deducts the outgoing amount from the source
account. A complete banking transfer must also credit the target account and
persist both account changes atomically in a database transaction. This sample
does not persist account balances; it persists transaction history.

## Suggested test cases
- `test_deposit_success`: a valid deposit is saved and increases the balance.
- `test_deposit_zero_or_negative`: raises `InvalidTransactionException`.
- `test_withdraw_success`: a valid withdrawal is saved and reduces the balance.
- `test_withdraw_insufficient_funds`: raises `InsufficientFundsException`.
- `test_transfer_success`: outgoing transfer is saved and reduces source balance.
- `test_transfer_invalid_target`: missing or same-account target raises `InvalidTransactionException`.
- `test_transfer_insufficient_funds`: raises `InsufficientFundsException`.
- `test_database_connection_failure`: database failure raises `DatabaseOperationException`.
- `test_get_by_account`: returns only transactions for the requested account.

## Notes
- ODBC parameters are positional; the order of values must match the order of `?` placeholders.
- Amounts use Python `Decimal` to avoid floating-point rounding issues.
- Database operations use explicit commit/rollback and close cursors/connections.
- Do not submit real database passwords or secrets in the project.

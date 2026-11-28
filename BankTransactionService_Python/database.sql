-- Run this script in your SQL Server database (BankDB).
CREATE TABLE Transactions
(
    Id VARCHAR(36) NOT NULL PRIMARY KEY,
    AccountId VARCHAR(50) NOT NULL,
    Amount DECIMAL(18, 2) NOT NULL,
    Type VARCHAR(20) NOT NULL,
    Timestamp DATETIME2 NOT NULL
);

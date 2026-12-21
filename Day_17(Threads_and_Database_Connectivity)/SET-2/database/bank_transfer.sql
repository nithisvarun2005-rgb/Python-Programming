CREATE DATABASE Day17BankDB;

USE Day17BankDB;

CREATE TABLE Accounts (
    account_id INT PRIMARY KEY,
    account_holder VARCHAR(100) NOT NULL,
    balance DECIMAL(12, 2) NOT NULL
        CHECK (balance >= 0)
);


INSERT INTO Accounts
    (account_id, account_holder, balance)
VALUES
    (101, 'Arun', 10000.00),
    (102, 'Bala', 8000.00),
    (103, 'Charan', 5000.00),
    (104, 'Deepa', 12000.00);

CREATE TABLE TransferHistory (
    transfer_id INT IDENTITY(1,1) PRIMARY KEY,
    from_account INT NOT NULL,
    to_account INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    transfer_date DATETIME DEFAULT GETDATE(),
    status VARCHAR(30) NOT NULL
);

CREATE OR ALTER PROCEDURE usp_TransferMoney
    @from_account INT,
    @to_account INT,
    @amount DECIMAL(12, 2),
    @status VARCHAR(100) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        IF @amount <= 0
            THROW 50001, 'Amount must be greater than zero.', 1;

        IF @from_account = @to_account
            THROW 50002, 'Cannot transfer to the same account.', 1;

        IF NOT EXISTS (
            SELECT 1 FROM Accounts
            WHERE account_id = @from_account
        )
            THROW 50003, 'Source account not found.', 1;

        IF NOT EXISTS (
            SELECT 1 FROM Accounts
            WHERE account_id = @to_account
        )
            THROW 50004, 'Destination account not found.', 1;

        UPDATE Accounts
        SET balance = balance - @amount
        WHERE account_id = @from_account
          AND balance >= @amount;

        IF @@ROWCOUNT = 0
            THROW 50005, 'Insufficient balance.', 1;

        UPDATE Accounts
        SET balance = balance + @amount
        WHERE account_id = @to_account;

        INSERT INTO TransferHistory
            (from_account, to_account, amount, status)
        VALUES
            (@from_account, @to_account, @amount, 'SUCCESS');

        COMMIT TRANSACTION;

        SET @status = 'Transfer completed successfully.';
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @status = ERROR_MESSAGE();
    END CATCH
END;

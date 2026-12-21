
IF DB_ID('OrderServiceDB') IS NULL
    CREATE DATABASE OrderServiceDB;
GO

USE OrderServiceDB;
GO

-- Products table
IF OBJECT_ID('Products', 'U') IS NULL
BEGIN
    CREATE TABLE Products (
        ProductID INT IDENTITY(1,1) PRIMARY KEY,
        ProductName VARCHAR(100) NOT NULL,
        Price DECIMAL(10,2) NOT NULL,
        Stock INT NOT NULL
    );
END;
GO

-- Orders table
IF OBJECT_ID('Orders', 'U') IS NULL
BEGIN
    CREATE TABLE Orders (
        OrderID INT IDENTITY(1,1) PRIMARY KEY,
        CustomerName VARCHAR(100) NOT NULL,
        ProductID INT NOT NULL,
        Quantity INT NOT NULL,
        TotalAmount DECIMAL(10,2) NOT NULL,
        OrderStatus VARCHAR(30) DEFAULT 'PLACED',
        OrderDate DATETIME DEFAULT GETDATE(),

        CONSTRAINT FK_Orders_Products
        FOREIGN KEY (ProductID)
        REFERENCES Products(ProductID)
    );
END;
GO

-- Insert sample products only if they do not exist
IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductName = 'Laptop')
    INSERT INTO Products (ProductName, Price, Stock)
    VALUES ('Laptop', 55000, 10);

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductName = 'Mouse')
    INSERT INTO Products (ProductName, Price, Stock)
    VALUES ('Mouse', 800, 50);

IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductName = 'Keyboard')
    INSERT INTO Products (ProductName, Price, Stock)
    VALUES ('Keyboard', 1500, 25);
GO

-- View for order summary
CREATE OR ALTER VIEW vw_OrderSummary
AS
SELECT
    o.OrderID,
    o.CustomerName,
    p.ProductName,
    o.Quantity,
    o.TotalAmount,
    o.OrderStatus,
    o.OrderDate
FROM Orders o
INNER JOIN Products p
    ON o.ProductID = p.ProductID;
GO

-- Stored procedure to place an order
CREATE OR ALTER PROCEDURE usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        IF @Quantity <= 0
            THROW 50001, 'Quantity must be greater than zero.', 1;

        DECLARE @Stock INT;
        DECLARE @Price DECIMAL(10,2);

        SELECT
            @Stock = Stock,
            @Price = Price
        FROM Products WITH (UPDLOCK, HOLDLOCK)
        WHERE ProductID = @ProductID;

        IF @Stock IS NULL
            THROW 50002, 'Product not found.', 1;

        IF @Stock < @Quantity
            THROW 50003, 'Insufficient stock. Order cancelled.', 1;

        UPDATE Products
        SET Stock = Stock - @Quantity
        WHERE ProductID = @ProductID;

        INSERT INTO Orders (
            CustomerName,
            ProductID,
            Quantity,
            TotalAmount,
            OrderStatus
        )
        VALUES (
            @CustomerName,
            @ProductID,
            @Quantity,
            @Price * @Quantity,
            'PLACED'
        );

        COMMIT TRANSACTION;

        SELECT
            'SUCCESS' AS Result,
            SCOPE_IDENTITY() AS OrderID,
            'Order placed successfully.' AS Message;

    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;
    END CATCH;
END;
GO


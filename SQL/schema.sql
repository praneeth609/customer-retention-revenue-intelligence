USE customer_revenue_db;

CREATE TABLE transactions (
    invoice_no VARCHAR(20),
    stock_code VARCHAR(20),
    description TEXT,
    quantity INT,
    invoice_date DATETIME,
    unit_price DECIMAL(10,2),
    customer_id VARCHAR(20),
    country VARCHAR(100),
    revenue DECIMAL(10,2)
);
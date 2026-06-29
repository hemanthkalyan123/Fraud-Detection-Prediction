CREATE DATABASE invoice_system;

USE invoice_system;

CREATE TABLE invoices (
    invoice_id INT PRIMARY KEY AUTO_INCREMENT,
    vendor VARCHAR(100),
    invoice_date DATE,
    amount DECIMAL(10,2),
    gst DECIMAL(10,2),
    payment_status VARCHAR(30),
    duplicate_invoice VARCHAR(10),
    risk_score FLOAT,
    fraud VARCHAR(10)
);
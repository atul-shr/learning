-- MySQL initialization script
-- Create sample tables for PySpark

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10, 2),
    hire_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    product_name VARCHAR(100),
    quantity INT,
    price DECIMAL(10, 2),
    sale_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

-- Insert sample data
INSERT INTO employees (name, department, salary, hire_date) VALUES
('John Doe', 'Sales', 75000.00, '2022-01-15'),
('Jane Smith', 'Engineering', 95000.00, '2021-06-20'),
('Bob Johnson', 'Sales', 70000.00, '2023-02-10'),
('Alice Brown', 'Engineering', 98000.00, '2020-11-05'),
('Charlie Wilson', 'HR', 65000.00, '2023-05-12');

INSERT INTO sales (employee_id, product_name, quantity, price, sale_date) VALUES
(1, 'Laptop', 2, 1200.00, '2025-01-10'),
(1, 'Mouse', 5, 25.00, '2025-01-12'),
(2, 'Keyboard', 3, 75.00, '2025-01-15'),
(3, 'Monitor', 1, 350.00, '2025-01-18'),
(4, 'Laptop', 1, 1200.00, '2025-01-20'),
(3, 'USB Cable', 10, 5.00, '2025-01-22');

-- Create indexes for better performance
CREATE INDEX idx_employees_department ON employees(department);
CREATE INDEX idx_sales_employee_id ON sales(employee_id);
CREATE INDEX idx_sales_date ON sales(sale_date);

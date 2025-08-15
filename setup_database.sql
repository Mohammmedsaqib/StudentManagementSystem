-- Student Management System Database Setup
-- Run this script in MySQL to manually create the database and table

-- Create database
CREATE DATABASE IF NOT EXISTS studentmanagementsystem;

-- Use the database
USE studentmanagementsystem;

-- Create student table
CREATE TABLE IF NOT EXISTS student (
    id INT NOT NULL PRIMARY KEY,
    name VARCHAR(30),
    mobile VARCHAR(10),
    email VARCHAR(30),
    address VARCHAR(100),
    gender VARCHAR(20),
    dob VARCHAR(20),
    time VARCHAR(50)
);

-- Insert sample data (optional)
INSERT INTO student (id, name, mobile, email, address, gender, dob, time) VALUES
(1, 'John Doe', '1234567890', 'john@example.com', '123 Main St', 'Male', '1995-01-15', '2024-01-01 10:00:00'),
(2, 'Jane Smith', '0987654321', 'jane@example.com', '456 Oak Ave', 'Female', '1996-05-20', '2024-01-01 10:00:00');

-- Show the created table structure
DESCRIBE student;

-- Show sample data
SELECT * FROM student;

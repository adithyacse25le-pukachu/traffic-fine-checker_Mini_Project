CREATE DATABASE traffic_db;

USE traffic_db;

CREATE TABLE fines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_no VARCHAR(20),
    owner_name VARCHAR(50),
    violation VARCHAR(100),
    fine_amount INT,
    date DATE
);
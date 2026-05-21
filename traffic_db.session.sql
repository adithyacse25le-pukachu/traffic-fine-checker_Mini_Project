USE traffic_db;

CREATE TABLE fines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_no VARCHAR(20),
    owner_name VARCHAR(50),
    violation VARCHAR(100),
    fine_amount INT,
    date DATE
);

ALTER TABLE fines MODIFY date DATETIME;
INSERT INTO fines (vehicle_no, owner_name, violation, fine_amount, date)
VALUES
('KA01AB1234','Ravi','No Helmet',500,NOW()),
('KA01AB1234','Ravi','Signal Jump',1000,NOW()),
('AP09XY5678','Suresh','Over Speed',1500,NOW()),
('TS10CD8899','Rahul','No Seatbelt',300,NOW()),
('TN22GH7788','Kiran','Wrong Parking',700,NOW()),
('DL01AA9999','Amit','Drunk Driving',2000,NOW());
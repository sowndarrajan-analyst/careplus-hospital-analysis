-- create schema
CREATE DATABASE careplus_hospital_db;
USE careplus_hospital_db;

-- create tables
CREATE TABLE patients (
patient_id INT,
age_group VARCHAR(20),
gender VARCHAR(20),
city VARCHAR(50)
);

CREATE TABLE visits (
visit_id INT,
patient_id INT,
doctor_id INT,
department_id INT,
visit_date DATE,
arrival_time DATETIME,
consultation_start DATETIME,
discharge_time DATETIME,
visit_type VARCHAR(50),
visit_status VARCHAR(50)
);

CREATE TABLE doctors (
doctor_id INT,
doctor_name VARCHAR(50),
department_id INT,
specialization VARCHAR(100)
);

CREATE TABLE departments (
department_id INT,
department_name VARCHAR(100)
);

CREATE TABLE billing (
bill_id INT,
visit_id INT,
consultation_fee DECIMAL(10,2),
test_fee DECIMAL(10,2),
medicine_fee DECIMAL(10,2),
total_bill DECIMAL(10,2),
payment_mode VARCHAR(50),
payment_status VARCHAR(50)
);

CREATE TABLE feedback (
feedback_id INT,
visit_id INT,
rating INT,
feedback_date DATE,
feedback_comment VARCHAR(1000)
);


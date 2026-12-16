-- create table
CREATE TABLE billing_clean     LIKE billing;
CREATE TABLE departments_clean LIKE departments;
CREATE TABLE doctors_clean     LIKE doctors;
CREATE TABLE patients_clean    LIKE patients;
CREATE TABLE feedback_clean    LIKE feedback;
CREATE TABLE visits_clean      LIKE visits;

-- alter table
ALTER TABLE feedback_clean ADD COLUMN rating_category VARCHAR(10);

ALTER TABLE visits_clean
    ADD COLUMN waiting_time DECIMAL(6,1),
    ADD COLUMN consultation_duration DECIMAL(6,1),
    ADD COLUMN total_visit_duration DECIMAL(6,1),
    ADD COLUMN visit_month VARCHAR(15),
    ADD COLUMN day_of_week VARCHAR(15),
    ADD COLUMN weekend VARCHAR(5),
    ADD COLUMN arrival_hour INT,
    ADD COLUMN time_slot VARCHAR(15);
    
-- verification
SELECT COUNT(*) FROM visits;         -- 
SELECT COUNT(*) FROM visits_clean;   -- rendum same irukkanum

SELECT COUNT(*) FROM visits_clean WHERE consultation_start IS NULL;
SELECT COUNT(*) FROM visits_clean WHERE waiting_time IS NULL;
SELECT * FROM visits_clean LIMIT 10;



-- Alter table Ent to ENT
SET SQL_SAFE_UPDATES = 0;
UPDATE departments_clean SET department_name = 'ENT' WHERE department_name = 'Ent';
UPDATE doctors_clean SET specialization = 'ENT Surgeon' WHERE specialization = 'Ent Surgeon';
SET SQL_SAFE_UPDATES = 1;
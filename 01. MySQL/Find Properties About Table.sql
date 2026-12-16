DESC billing;
DESC departments;
DESC doctors;
DESC feedback;
DESC patients;
DESC visits;


-- billing
SELECT COUNT(*) AS count_billing FROM billing;
-- SELECT COUNT(*) AS duplicates_count FROM billing GROUP BY bill_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT bill_id) AS duplicate_billing FROM billing;
SELECT SUM(
(bill_id IS NULL) +
(visit_id IS NULL) +
(consultation_fee IS NULL) +
(test_fee IS NULL) +
(medicine_fee IS NULL) +
(total_bill IS NULL) +
(payment_mode IS NULL) +
(payment_status IS NULL)) 
AS count_null
FROM billing;
SELECT
SUM(bill_id IS NULL),
SUM(visit_id IS NULL),
SUM(consultation_fee IS NULL),
SUM(test_fee IS NULL),
SUM(medicine_fee IS NULL),
SUM(total_bill IS NULL),
SUM(payment_mode IS NULL),
SUM(payment_status IS NULL) 
AS count_null
FROM billing;


-- departments
SELECT COUNT(*) AS count_departments_row FROM departments;
-- SELECT COUNT(*) AS duplicates_count_departments FROM departments GROUP BY department_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT department_id) AS duplicate_departments FROM departments;
SELECT SUM(
(department_id IS NULL) +
(department_name IS NULL)
)
AS count_department_null
FROM departments;
SELECT
SUM(department_id IS NULL),
SUM(department_name IS NULL)
FROM departments;


-- doctors
SELECT COUNT(*) AS count_doctors_row FROM doctors;
-- SELECT COUNT(*) AS duplicates_count_doctors FROM doctors GROUP BY doctor_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT doctor_id) AS duplicate_doctors FROM doctors;
SELECT SUM(
(doctor_id IS NULL) +
(doctor_name IS NULL) +
(department_id IS NULL) +
(specialization IS NULL)
)
AS count_doctors_null
FROM doctors;
SELECT
SUM(doctor_id IS NULL),
SUM(doctor_name IS NULL),
SUM(department_id IS NULL),
SUM(specialization IS NULL)
FROM doctors;


-- feedback
SELECT COUNT(*) AS count_feedback_row FROM feedback;
-- SELECT COUNT(*) AS duplicates_count_feedback FROM feedback GROUP BY feedback_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT feedback_id) AS duplicate_feedback FROM feedback;
SELECT SUM(
(feedback_id IS NULL) +
(visit_id IS NULL) +
(rating IS NULL) +
(feedback_date IS NULL) +
(feedback_comment IS NULL)
)
AS count_feedback_null
FROM feedback;
SELECT
SUM(feedback_id IS NULL),
SUM(visit_id IS NULL),
SUM(rating IS NULL),
SUM(feedback_date IS NULL),
SUM(feedback_comment IS NULL)
FROM feedback;


-- patients
SELECT COUNT(*) AS count_patients_row FROM patients;
-- SELECT COUNT(*) AS duplicates_count_patients FROM patients GROUP BY patient_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT patient_id) AS duplicate_patients FROM patients;
SELECT SUM(
(patient_id IS NULL) +
(age_group IS NULL) +
(gender IS NULL) +
(city IS NULL)
)
AS count_patients_null
FROM patients;
SELECT
SUM(patient_id IS NULL),
SUM(age_group IS NULL),
SUM(gender IS NULL),
SUM(city IS NULL)
FROM patients;


-- visits
SELECT COUNT(*) AS count_visits_row FROM visits;
-- SELECT COUNT(*) AS duplicates_count_visits FROM visits GROUP BY visit_id HAVING COUNT(*) > 1;
SELECT COUNT(*) - COUNT(DISTINCT visit_id) AS duplicate_visits FROM visits;
SELECT SUM(
(visit_id IS NULL) +
(patient_id IS NULL) +
(doctor_id IS NULL) +
(department_id IS NULL) +
(visit_date IS NULL) +
(arrival_time IS NULL) +
(consultation_start IS NULL) +
(discharge_time IS NULL) +
(visit_type IS NULL) +
(visit_status IS NULL)
)
AS count_visits_null
FROM visits;
SELECT
SUM(visit_id IS NULL),
SUM(patient_id IS NULL),
SUM(doctor_id IS NULL),
SUM(department_id IS NULL),
SUM(visit_date IS NULL),
SUM(arrival_time IS NULL),
SUM(consultation_start IS NULL),
SUM(discharge_time IS NULL),
SUM(visit_type IS NULL),
SUM(visit_status IS NULL)
FROM visits;




-- Check foreign key
SELECT TABLE_NAME, COLUMN_NAME, CONSTRAINT_NAME,
       REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'careplus_hospital_db'
  AND REFERENCED_TABLE_NAME IS NOT NULL;

-- relationships
SELECT 'visits.patient_id NULL' AS check_name, COUNT(*) AS count FROM visits WHERE patient_id IS NULL
UNION ALL
SELECT 'visits.doctor_id NULL', COUNT(*) FROM visits WHERE doctor_id IS NULL
UNION ALL
SELECT 'visits.department_id NULL', COUNT(*) FROM visits WHERE department_id IS NULL
UNION ALL
SELECT 'doctors.department_id NULL', COUNT(*) FROM doctors WHERE department_id IS NULL
UNION ALL
SELECT 'billing.visit_id NULL', COUNT(*) FROM billing WHERE visit_id IS NULL
UNION ALL
SELECT 'feedback.visit_id NULL', COUNT(*) FROM feedback WHERE visit_id IS NULL;


SELECT COUNT(*) AS dept_mismatch
FROM visits v
JOIN doctors d ON v.doctor_id = d.doctor_id
WHERE v.department_id <> d.department_id;


-- Find orphan
SELECT 'visits -> patients' AS relation, COUNT(*) AS orphans
FROM visits v LEFT JOIN patients p ON v.patient_id = p.patient_id WHERE p.patient_id IS NULL
UNION ALL
SELECT 'visits -> doctors', COUNT(*)
FROM visits v LEFT JOIN doctors d ON v.doctor_id = d.doctor_id WHERE d.doctor_id IS NULL
UNION ALL
SELECT 'visits -> departments', COUNT(*)
FROM visits v LEFT JOIN departments dp ON v.department_id = dp.department_id WHERE dp.department_id IS NULL
UNION ALL
SELECT 'doctors -> departments', COUNT(*)
FROM doctors d LEFT JOIN departments dp ON d.department_id = dp.department_id WHERE dp.department_id IS NULL
UNION ALL
SELECT 'billing -> visits', COUNT(*)
FROM billing b LEFT JOIN visits v ON b.visit_id = v.visit_id WHERE v.visit_id IS NULL
UNION ALL
SELECT 'feedback -> visits', COUNT(*)
FROM feedback f LEFT JOIN visits v ON f.visit_id = v.visit_id WHERE v.visit_id IS NULL;
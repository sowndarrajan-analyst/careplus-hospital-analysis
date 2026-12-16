import warnings
warnings.filterwarnings("ignore",message="pandas only supports SQLAlchemy")
import pandas as pd
from db_connect import connection


# Analyze Patients volume
# Unique patients
print(pd.read_sql("SELECT COUNT(DISTINCT patient_id) AS unique_patients FROM visits", connection))

# Age group, gender, city
print(pd.read_sql("""
    SELECT p.age_group, COUNT(*) AS visits
    FROM visits v
    JOIN patients p ON v.patient_id = p.patient_id
    GROUP BY p.age_group
    ORDER BY visits DESC
""", connection))

print(pd.read_sql("""
    SELECT p.gender, COUNT(*) AS visits
    FROM visits v
    JOIN patients p ON v.patient_id = p.patient_id
    GROUP BY p.gender
""", connection))

print(pd.read_sql("""
    SELECT p.city, COUNT(*) AS visits
    FROM visits v
    JOIN patients p ON v.patient_id = p.patient_id
    GROUP BY p.city
    ORDER BY visits DESC
    LIMIT 10
""", connection))


# Analyze Billing amounts
# Total billing
print(pd.read_sql("SELECT SUM(total_bill) AS total_billing FROM billing", connection))

# Department-wise billing
print(pd.read_sql("""
    SELECT d.department_name,
           COUNT(*) AS bills,
           SUM(b.total_bill) AS total_billing,
           ROUND(AVG(b.total_bill), 1) AS avg_bill
    FROM billing b
    JOIN visits v ON b.visit_id = v.visit_id
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY total_billing DESC
""", connection))

# Payment status and payment mode
print(pd.read_sql("""
    SELECT payment_status, COUNT(*) AS bills, SUM(total_bill) AS total_billing
    FROM billing
    GROUP BY payment_status
""", connection))

print(pd.read_sql("""
    SELECT payment_mode, COUNT(*) AS bills, SUM(total_bill) AS total_billing
    FROM billing
    GROUP BY payment_mode
    ORDER BY total_billing DESC
""", connection))

# Department x payment status (PDF question)
print(pd.read_sql("""
    SELECT d.department_name, b.payment_status, SUM(b.total_bill) AS total_billing
    FROM billing b
    JOIN visits v ON b.visit_id = v.visit_id
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name, b.payment_status
    ORDER BY d.department_name
""", connection))



# Analyze Feedback rating
# Overall
print(pd.read_sql("""
    SELECT COUNT(*) AS feedback_count, ROUND(AVG(rating), 2) AS avg_rating
    FROM feedback
""", connection))

# Rating distribution
print(pd.read_sql("""
    SELECT rating, COUNT(*) AS count
    FROM feedback
    GROUP BY rating
    ORDER BY rating
""", connection))

# Department-wise rating
print(pd.read_sql("""
    SELECT d.department_name,
           COUNT(*) AS feedback_count,
           ROUND(AVG(f.rating), 2) AS avg_rating
    FROM feedback f
    JOIN visits v ON f.visit_id = v.visit_id
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY avg_rating
""", connection))

# Rating vs waiting time (lower satisfaction pattern)
print("\nRating vs waiting Time")
print(pd.read_sql("""
    SELECT f.rating,
           COUNT(*) AS visits,
           ROUND(AVG(TIMESTAMPDIFF(MINUTE, v.arrival_time, v.consultation_start)), 1) AS avg_wait_min
    FROM feedback f
    JOIN visits v ON f.visit_id = v.visit_id
    WHERE v.consultation_start IS NOT NULL
    GROUP BY f.rating
    ORDER BY f.rating
""", connection))



# Analyze Department Activity
# Department-wise volume
print(pd.read_sql("""
    SELECT d.department_name, COUNT(*) AS total_visits
    FROM visits v
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY total_visits DESC
""", connection))

# Department x visit status
print(pd.read_sql("""
    SELECT d.department_name, v.visit_status, COUNT(*) AS visits
    FROM visits v
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name, v.visit_status
    ORDER BY d.department_name, visits DESC
""", connection))

# Department x visit type
print(pd.read_sql("""
    SELECT d.department_name, v.visit_type, COUNT(*) AS visits
    FROM visits v
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name, v.visit_type
    ORDER BY d.department_name
""", connection))

# Waiting time and consultation duration by department
print(pd.read_sql("""
    SELECT d.department_name,
           COUNT(*) AS completed_visits,
           ROUND(AVG(TIMESTAMPDIFF(MINUTE, v.arrival_time, v.consultation_start)), 1) AS avg_wait_min,
           ROUND(AVG(TIMESTAMPDIFF(MINUTE, v.consultation_start, v.discharge_time)), 1) AS avg_consult_min,
           ROUND(AVG(TIMESTAMPDIFF(MINUTE, v.arrival_time, v.discharge_time)), 1) AS avg_total_min
    FROM visits v
    JOIN departments d ON v.department_id = d.department_id
    WHERE v.consultation_start IS NOT NULL AND v.discharge_time IS NOT NULL
    GROUP BY d.department_name
    ORDER BY avg_wait_min DESC
""", connection))

# Doctor workload per department
print(pd.read_sql("""
    SELECT d.department_name,
           COUNT(DISTINCT doc.doctor_id) AS doctors,
           COUNT(*) AS total_visits,
           ROUND(COUNT(*) / COUNT(DISTINCT doc.doctor_id), 1) AS visits_per_doctor
    FROM visits v
    JOIN doctors doc ON v.doctor_id = doc.doctor_id
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY visits_per_doctor DESC
""", connection))

# Department x month
print(pd.read_sql("""
    SELECT d.department_name, MONTH(v.visit_date) AS month_no, COUNT(*) AS visits
    FROM visits v
    JOIN departments d ON v.department_id = d.department_id
    GROUP BY d.department_name, MONTH(v.visit_date)
    ORDER BY d.department_name, month_no
""", connection).to_string())
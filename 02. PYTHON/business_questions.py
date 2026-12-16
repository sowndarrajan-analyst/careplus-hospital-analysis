import warnings
warnings.filterwarnings("ignore",message="pandas only supports SQLAlchemy")
from db_connect import connection
import pandas as pd

# BQ1: Total visits and by department
print("BQ1:  How many patient visits occurred in total and by department?")
print(pd.read_sql("SELECT COUNT(*) AS total_visits FROM visits_clean", connection))

bq1 = pd.read_sql("""
    SELECT d.department_name, COUNT(*) AS total_visits
    FROM visits_clean v
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY total_visits DESC
""", connection)
print(bq1)


# BQ2: Which departments have the highest patient volume?
print("BQ2: Which departments have the highest patient volume?")

bq2 = pd.read_sql("""
    SELECT d.department_name, COUNT(*) AS total_visits
    FROM visits_clean v
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY total_visits DESC
    LIMIT 3
""", connection)
print(bq2)



# BQ3: What are average and median waiting times by department?
print("BQ3: What are average and median waiting times by department?")

bq3 = pd.read_sql("""
    SELECT department_name,
           COUNT(*) AS completed_visits,
           ROUND(AVG(waiting_time), 1) AS avg_wait_min,
           ROUND(AVG(CASE WHEN rn IN (FLOOR((cnt + 1) / 2), CEIL((cnt + 1) / 2))
                          THEN waiting_time END), 1) AS median_wait_min
    FROM (
        SELECT d.department_name, v.waiting_time,
               ROW_NUMBER() OVER (PARTITION BY d.department_name ORDER BY v.waiting_time) AS rn,
               COUNT(*) OVER (PARTITION BY d.department_name) AS cnt
        FROM visits_clean v
        JOIN departments_clean d ON v.department_id = d.department_id
        WHERE v.waiting_time IS NOT NULL
    ) t
    GROUP BY department_name
    ORDER BY avg_wait_min DESC
""", connection)
print(bq3)


# BQ4: Which days or months have the highest patient arrivals?
print("BQ4: Which days or months have the highest patient arrivals?")

# Month-wise
bq4_month = pd.read_sql("""
    SELECT visit_month, COUNT(*) AS total_visits
    FROM visits_clean
    GROUP BY visit_month
    ORDER BY total_visits DESC LIMIT 1
""", connection)
print(bq4_month)

# Day-wise
bq4_day = pd.read_sql("""
    SELECT day_of_week, COUNT(*) AS total_visits
    FROM visits_clean
    GROUP BY day_of_week
    ORDER BY total_visits DESC LIMIT 1
""", connection)
print(bq4_day)



# BQ5: What is the total billing amount by department and payment status?
print("BQ5: What is the total billing amount by department and payment status?")

bq5 = pd.read_sql("""
    SELECT d.department_name, b.payment_status,
           COUNT(*) AS bills,
           SUM(b.total_bill) AS total_billing
    FROM billing_clean b
    JOIN visits_clean v ON b.visit_id = v.visit_id
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY d.department_name, b.payment_status
    ORDER BY d.department_name, total_billing DESC
""", connection)
print(bq5)


# BQ6: Which doctors or departments have the largest workload?
print("BQ6: Which doctors or departments have the largest workload?")

# Doctor-wise (top 03)
bq6_doctor = pd.read_sql("""
    SELECT doc.doctor_name, d.department_name, COUNT(*) AS total_visits
    FROM visits_clean v
    JOIN doctors_clean doc ON v.doctor_id = doc.doctor_id
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY doc.doctor_id, doc.doctor_name, d.department_name
    ORDER BY total_visits DESC
    LIMIT 3
""", connection)
print(bq6_doctor)

# Department-wise (visits per doctor)
bq6_dept = pd.read_sql("""
    SELECT d.department_name,
           COUNT(*) AS total_visits,
           COUNT(DISTINCT v.doctor_id) AS doctors,
           ROUND(COUNT(*) / COUNT(DISTINCT v.doctor_id), 1) AS visits_per_doctor
    FROM visits_clean v
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY visits_per_doctor DESC LIMIT 3
""", connection)
print(bq6_dept)



# BQ7: How do feedback ratings vary by department?
print("BQ7: How do feedback ratings vary by department?")

bq7 = pd.read_sql("""
    SELECT d.department_name,
           COUNT(*) AS feedback_count,
           ROUND(AVG(f.rating), 2) AS avg_rating,
           MIN(f.rating) AS min_rating,
           MAX(f.rating) AS max_rating,
           SUM(f.rating_category = 'Low') AS low_ratings
    FROM feedback_clean f
    JOIN visits_clean v ON f.visit_id = v.visit_id
    JOIN departments_clean d ON v.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY avg_rating ASC
""", connection)
print(bq7)



# BQ8: Are waiting times different between visit types?
print("BQ8: Are waiting times different between visit types?")

bq8 = pd.read_sql("""
    SELECT visit_type,
           COUNT(*) AS completed_visits,
           ROUND(AVG(waiting_time), 1) AS avg_wait_min,
           ROUND(AVG(CASE WHEN rn IN (FLOOR((cnt + 1) / 2), CEIL((cnt + 1) / 2))
                          THEN waiting_time END), 1) AS median_wait_min,
           MAX(waiting_time) AS max_wait_min
    FROM (
        SELECT visit_type, waiting_time,
               ROW_NUMBER() OVER (PARTITION BY visit_type ORDER BY waiting_time) AS rn,
               COUNT(*) OVER (PARTITION BY visit_type) AS cnt
        FROM visits_clean
        WHERE waiting_time IS NOT NULL
    ) t
    GROUP BY visit_type
    ORDER BY avg_wait_min DESC""", connection)
print(bq8)
# CarePlus Hospital: Operations & Patient Experience Analysis

An end-to-end data analytics project for **CarePlus Hospital** (fictional / anonymized data).
Hospital management wanted to understand patient visits, waiting times, department workload, billing and patient feedback, because some departments have long waits and patient volume varies across days and months.

**Student:** Sowndarrajan S
**Course:** Data Analytics, VEBBOX Software Solutions, Kumbakonam
**Submission date:** 17 December 2026

---

## Workflow

```
MySQL  →  Python (Pandas)  →  Excel  →  Tableau Story
(store)   (clean + analyze)   (validate)  (present)
```

| Step | Tool | What was done |
|------|------|---------------|
| 1 | **MySQL** | Created `careplus_hospital_db`, imported 6 raw tables, checked row counts / duplicates / nulls / orphan records, added primary and foreign keys, created `*_clean` tables |
| 2 | **Python** | Connected with `mysql.connector`, retrieved tables with `pd.read_sql`, cleaned data, created analysis fields, answered the 8 business questions |
| 3 | **Excel** | Imported clean data, validated totals against SQL/Python, built pivot tables and an insights sheet |
| 4 | **Tableau** | Built 14 sheets, 4 dashboards and an interactive Story with recommendations |

---

## Dataset

| Table | Rows | Description |
|-------|------|-------------|
| patients | 8,000 | age group, gender, city |
| visits | 16,000 | visit date, arrival / consultation / discharge time, visit type, status |
| doctors | 39 | name, department, specialization |
| departments | 10 | department names |
| billing | 15,085 | fees, total bill, payment mode and status |
| feedback | 11,461 | rating, date, comment |

Period covered: **January to December 2025**.

---

## Data Cleaning (Python)

- No duplicate IDs found (checked in SQL)
- Missing `patients.city` → `"Not Provided"`; missing `feedback_comment` → `"No Comments"`
- Visits with no `consultation_start` / `discharge_time` kept as NULL (not completed visits), so they are excluded from waiting-time calculations
- Standardized text (title case, trimmed spaces), `Ent` → `ENT`, `Upi` → `UPI`
- Converted date columns to proper datetime types

**New fields created:** `waiting_time`, `consultation_duration`, `total_visit_duration` (minutes), `visit_month`, `day_of_week`, `weekend`, `arrival_hour`, `time_slot` (Morning / Afternoon / Evening), `rating_category` (Low / Neutral / High).

---

## Key Findings

| Measure | Value |
|---------|-------|
| Total visits | 16,000 |
| Average waiting time | 39.6 min |
| Total billing | ₹3.67 crore |
| Average rating | 3.9 / 5 |

**Volume and demand**
- General Medicine has the highest volume (3,491 visits), then Emergency (2,169) and Orthopedics (1,773)
- Demand is uneven: Monday is the busiest day (3,029 visits) and Sunday the quietest (1,332)

**Waiting time**
- Longest waits: Orthopedics (55.3 min), Neurology (52.7), General Medicine (50.9)
- By visit type: Walk-In 57.3 min, Follow-Up 39.3, Appointment 32.1, Emergency 4.3
- Worst slot: Monday morning (52.2 min)

**Workload**
- General Medicine: 581.8 visits per doctor, vs 308.7 in Ophthalmology

**Patient feedback**
- Longer waits go together with lower ratings: patients who rated 1 waited 125 min on average, those who rated 5 waited 21 min
- The 3 slowest departments also have the highest low-rating share (Orthopedics 14.4%, Neurology 11.5%, General Medicine 11.1%)
- Note: this is a pattern, not proof of cause

**Billing**
- Pending and partially paid bills total about ₹57.3 lakh

---

## Recommendations

1. Set up a **triage counter** for Walk-Ins and promote appointment booking
2. Add **morning staff on Mondays** (Orthopedics, Neurology, General Medicine)
3. Add one more doctor or an extra shift in **General Medicine**
4. Set **wait-time targets** for the 3 slowest departments and review weekly
5. Start a **payment follow-up process** for pending and partial bills

---

## Repository Structure

```
├── 01. MySQL         SQL scripts, raw CSVs and database dump
├── 02. PYTHON        db_connect, retrieve, data_inspection, data_cleaning,
│                     create_columns, business_questions, export_file
├── 03. CLEAN DATA    Cleaned CSV files
├── 04. EXCEL         Validation workbook and Excel process notes
├── 05. TABLEAU       Tableau workbook (.twbx)
└── 06. PRESENTATION  Tableau Story exported as PDF
```

## How to Run the Python Scripts

1. Import the raw CSVs into MySQL (`careplus_hospital_db`) using the scripts in `01. MySQL`
2. Install the connector: `pip install mysql-connector-python pandas openpyxl`
3. Set your MySQL password as an environment variable: `DB_PASSWORD`
4. Run in this order: `data_inspection.py` → `data_cleaning.py` → `create_columns.py` → `business_questions.py` → `export_file.py`

## Tools Used

MySQL Workbench 8.0 · Python (Pandas, mysql-connector) · VS Code · Microsoft Excel · Tableau

---

*All data is fictional / anonymized and used for learning purposes only.*

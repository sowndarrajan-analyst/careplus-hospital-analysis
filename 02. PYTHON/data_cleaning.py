from retrieve import billing,departments,doctors,patients,feedback,visits
from db_connect import connection
import pandas as pd


# Duplicates
# As per SQL Queries checking, I don't found any Duplicate values

# Count Null
print(billing.isnull().sum())
print(departments.isnull().sum())
print(doctors.isnull().sum())
print(patients.isnull().sum())
print(feedback.isnull().sum())
print(visits.isnull().sum())


# find null rows
print(patients[patients['city'].isnull()].to_string())
visit_null_rows = visits[visits["consultation_start"].isnull() | visits["discharge_time"].isnull()]
print(visit_null_rows.to_string())
print((visits["consultation_start"].isnull() == visits["discharge_time"].isnull()).all())
print(visit_null_rows['visit_status'].value_counts())


# replace NUll
patients['city'] = patients['city'].fillna("Not Provided")
feedback['feedback_comment'] = feedback['feedback_comment'].fillna("No Comments")
    

# inconsistent Text changes
patients["gender"] = patients["gender"].str.title().str.strip()
patients["city"] = patients["city"].str.title().str.strip()
visits["visit_type"] = visits["visit_type"].str.title().str.strip()
visits["visit_status"] = visits["visit_status"].str.title().str.strip()
billing["payment_status"] = billing["payment_status"].str.title().str.strip()
billing["payment_mode"] = billing["payment_mode"].str.strip().str.title().replace({"Upi": "UPI"})
departments["department_name"] = departments["department_name"].str.title().str.strip().replace({"Ent": "ENT"})
doctors["specialization"] = doctors["specialization"].str.title().str.strip().replace({"Ent Surgeon": "ENT Surgeon"})


# inconsistent text check
text_cols = [
    (patients, "patients", ["age_group", "gender", "city"]),
    (visits, "visits", ["visit_type", "visit_status"]),
    (doctors, "doctors", ["specialization"]),
    (departments, "departments", ["department_name"]),
    (billing, "billing", ["payment_mode", "payment_status"]),
]
for df, name, cols in text_cols:
    for c in cols:
        print(f"\n--- {name}['{c}'] ---")
        print(df[c].value_counts(dropna=False))
        

# check invalid date & datetime
print(visits[["visit_date", "arrival_time", "consultation_start", "discharge_time"]].dtypes)
print(feedback["feedback_date"].dtype)

# Change the two column datetime types(oblect to datetime datatype)
visits["visit_date"] = pd.to_datetime(visits["visit_date"], errors="coerce")
feedback["feedback_date"] = pd.to_datetime(feedback["feedback_date"], errors="coerce")

# recheck the null
print(visits["visit_date"].isnull().sum()) # output 0
print(feedback["feedback_date"].isnull().sum()) # output 0
print(visits["visit_date"].min(), visits["visit_date"].max()) # 2025-01-01 00:00:00 2025-12-31 00:00:00
print(feedback["feedback_date"].min(), feedback["feedback_date"].max()) # 2025-01-01 00:00:00 2026-01-05 00:00:00


# check data types
tables = {
    "billing" : billing, "departments" : departments, "doctors" : doctors, "patients" : patients, "feedback" : feedback,
    "visits" : visits
}
for name,df in tables.items():
    print(f"\n---{name}---")
    print(df.dtypes)
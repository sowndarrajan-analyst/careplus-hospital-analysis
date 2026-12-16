from db_connect import connection
import data_cleaning,create_columns
from retrieve import billing,departments,doctors,patients,feedback,visits
import pandas as pd

import os
print(os.path.exists("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data"))

billing.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/billing.csv",index=False)
departments.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/departments.csv",index=False)
doctors.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/doctors.csv",index=False)
patients.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/patients.csv",index=False)
feedback.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/feedback.csv",index=False)
visits.to_csv("C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/visits.csv", index=False, na_rep="NULL")


path = "C:/Users/sownd/OneDrive/Desktop/Data Analyst/Projects/Project 01/data/clean data/careplus_clean.xlsx"
with pd.ExcelWriter(path) as writer:
    billing.to_excel(writer, sheet_name="billing", index=False)
    departments.to_excel(writer, sheet_name="departments", index=False)
    doctors.to_excel(writer, sheet_name="doctors", index=False)
    patients.to_excel(writer, sheet_name="patients", index=False)
    feedback.to_excel(writer, sheet_name="feedback", index=False)
    visits.to_excel(writer, sheet_name="visits", index=False)
    
print("file created")
from db_connect import connection
import pandas as pd
import warnings
warnings.filterwarnings("ignore",message="pandas only supports SQLAlchemy")


billing = pd.read_sql("select * from billing",connection)
departments = pd.read_sql("select * from departments",connection)
doctors = pd.read_sql("select * from doctors",connection)
feedback = pd.read_sql("select * from feedback",connection)
patients = pd.read_sql("select * from patients",connection)
visits = pd.read_sql("select * from visits",connection)
from retrieve import billing,departments,doctors,patients,feedback,visits

# billing
print(billing.shape)
print(billing.columns)
print(billing.dtypes)
print(billing.head())
print(billing.describe())

# departments
print(departments.shape)
print(departments.columns)
print(departments.dtypes)
print(departments.head())
print(departments.describe())

# doctors
print(doctors.shape)
print(doctors.columns)
print(doctors.dtypes)
print(doctors.head())
print(doctors.describe())

# patients
print(patients.shape)
print(patients.columns)
print(patients.dtypes)
print(patients.head())
print(patients.describe())

# feedback
print(feedback.shape)
print(feedback.columns)
print(feedback.dtypes)
print(feedback.head())
print(feedback.describe())

# visits
print(visits.shape)
print(visits.columns)
print(visits.dtypes)
print(visits.head())
print(visits.describe())
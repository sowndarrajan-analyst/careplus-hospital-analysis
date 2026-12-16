-- ADD Primary Key
ALTER TABLE billing ADD PRIMARY KEY (bill_id);
ALTER TABLE departments ADD PRIMARY KEY (department_id);
ALTER TABLE doctors ADD PRIMARY KEY (doctor_id);
ALTER TABLE feedback ADD PRIMARY KEY (feedback_id);
ALTER TABLE patients ADD PRIMARY KEY (patient_id);
ALTER TABLE visits ADD PRIMARY KEY (visit_id);

-- ADD Foreign Key
ALTER TABLE billing ADD FOREIGN KEY (visit_id) REFERENCES visits(visit_id);
ALTER TABLE doctors ADD FOREIGN KEY (department_id) REFERENCES departments(department_id);
ALTER TABLE feedback ADD FOREIGN KEY (visit_id) REFERENCES visits(visit_id);
ALTER TABLE visits ADD FOREIGN KEY (patient_id) REFERENCES patients(patient_id);
ALTER TABLE visits ADD FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id);
ALTER TABLE visits ADD FOREIGN KEY (department_id) REFERENCES departments(department_id);
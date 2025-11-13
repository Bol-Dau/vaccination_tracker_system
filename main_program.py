import sqlite3
# """importing sqlite3 in order to make connection with the database"""

# Make a connection to the database
conn = sqlite3.connect("health_data.db")

# Create a cursor that will be used to execute SQL codes
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    first_name TEXT,
    last_name TEXT,
    birth_date TEXT,
    gender TEXT,
    phone TEXT,
    city TEXT,
    country TEXT
);
""")

print("Created table: patients")


# INSERT Data into patients
# Corrected: Used single quotes for strings and fixed duplicate/incorrect patient IDs/names.
patient_data = [
    (1, 'Thomas', 'Jefferson', '2000-01-01', 'Male', '0780101000', 'Kigali', 'Rwanda'),
    (2, 'Henry', 'Ford', '2002-04-03', 'Male', '0780179033', 'Kigali', 'Rwanda'),
    (3, 'Babra', 'Sarah', '2003-10-05', 'Female', '0797900011', 'Nairobi', 'Kenya'),
    (4, 'Andrew', 'Smith', '2000-01-01', 'Male', '0780101000', 'Kigali', 'Rwanda'), # Unique name added
    (5, 'Happy', 'Case', '2000-01-01', 'Male', '0780101000', 'Kigali', 'Rwanda'), 
    (6, 'Ngozi', 'Okoro', '1995-05-15', 'Female', '08035544332', 'Lagos', 'Nigeria'),
    (7, 'Aiden', 'Mumo', '1988-11-20', 'Male', '0722114477', 'Nairobi', 'Kenya'),
    (8, 'Lindiwe', 'Zulu', '2001-08-03', 'Female', '0733558811', 'Cape Town', 'South Africa'),
    (9, 'Tariq', 'Hassan', '1992-03-29', 'Male', '01009988776', 'Cairo', 'Egypt'),
    (10, 'Adwoa', 'Dankwa', '1999-07-11', 'Female', '0245123456', 'Accra', 'Ghana'),
    (11, 'Youssef', 'El Fassi', '1985-04-19', 'Male', '0660678901', 'Marrakech', 'Morocco'),
    (12, 'Fatou', 'Sall', '2002-12-05', 'Female', '0771776655', 'Dakar', 'Senegal'), 
    (13, 'Didier', 'Mchana', '1990-10-25', 'Male', '0757443322', 'Dar es Salaam', 'Tanzania') 
]

cursor.executemany("""
INSERT INTO patients(patient_id, first_name, last_name, birth_date, gender, phone, city, country)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", patient_data)
print(f"Inserted {len(patient_data)} records into patients")


# ========================================================================
# --- PART 2: VACCINATION RECORDS TABLE (Created & Populated per Request) ---
# ========================================================================

# Using the exact column names you provided, plus a primary key for the table itself
cursor.execute("""
CREATE TABLE vaccination_records(
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    hepatitis_B_I TEXT,
    date_administered_I TEXT, 
    hepatitis_B_II TEXT,
    date_administered_II TEXT,
    hepatitis_B_III TEXT,
    date_administered_III TEXT, -- Corrected column name from previous error
    next_admin_date TEXT,
    
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);
""")
print("Created table: vaccination_records")

# INSERT Data into vaccination_records (10+ Records)
# NOTE: The first three dose columns (hepatitis_B_I, II, III) are used to record 
# the brand/type of the vaccine for that specific dose.
vaccination_records_data = [
    # Patient 1: Thomas J - Completed 3 doses
    (1, 'Engerix-B', '2023-01-10', 'Engerix-B', '2023-02-10', 'Engerix-B', '2023-07-10', '2033-07-10'),
    (5, 'Engerix-B', '2022-03-01', 'Engerix-B', '2022-04-01', 'Engerix-B', '2022-09-01', '2032-09-01'),
    (8, 'Engerix-B', '2022-10-10', 'Engerix-B', '2022-11-10', 'Engerix-B', '2023-04-10', '2033-04-10'),
]

# We are only inserting the patient_id, and then the 7 vaccination columns
cursor.executemany("""
INSERT INTO vaccination_records(patient_id, hepatitis_B_I, date_administered_I, 
                                hepatitis_B_II, date_administered_II, 
                                hepatitis_B_III, date_administered_III, next_admin_date)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", vaccination_records_data)
print(f"Inserted {len(vaccination_records_data)} records into vaccination_records")


# =======================================================
# --- PART 3: NOTIFICATIONS TABLE (Created per Request) ---
# =======================================================

cursor.execute("""
CREATE TABLE notifications (
    notification_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    notification_type TEXT NOT NULL, -- e.g., 'APPOINTMENT', 'REMINDER', 'CHECKUP'
    message TEXT NOT NULL,
    target_date TEXT,               -- The date the action is due (e.g., next dose)
    status TEXT DEFAULT 'PENDING',  -- e.g., 'PENDING', 'SENT', 'COMPLETED'
    
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);
""")
print("Created table: notifications")

# INSERT Data into notifications (10+ Records)
notifications_data = [
    # Next dose reminders
    (2, 'REMINDER', 'Henry Ford is due for his Hepatitis B Dose 3.', '2024-05-20', 'PENDING'),
    (3, 'APPOINTMENT', 'Babra Sarah has a booking for Hepatitis B Dose 2.', '2024-07-15', 'PENDING'),
    (6, 'REMINDER', 'Ngozi Okoro is due for her Hepatitis B Dose 3.', '2024-08-12', 'PENDING'),
    (7, 'APPOINTMENT', 'Aiden Mumo has a booking for Hepatitis B Dose 2.', '2024-09-01', 'SENT'),
    (9, 'REMINDER', 'Tariq Hassan is due for his Hepatitis B Dose 2.', '2024-11-05', 'PENDING'),
    (10, 'REMINDER', 'Adwoa Dankwa is due for her Hepatitis B Dose 3.', '2024-07-30', 'PENDING'),
    # General check-up reminders
    (1, 'CHECKUP', 'Annual health checkup for Thomas Jefferson.', '2025-01-01', 'PENDING'),
    (5, 'CHECKUP', 'Annual health checkup for Happy Case.', '2025-03-01', 'PENDING'),
    (8, 'CHECKUP', 'Annual health checkup for Lindiwe Zulu.', '2025-10-10', 'COMPLETED'),
    # Registration reminders
    (4, 'REGISTRATION', 'Follow up with Andrew Smith to schedule first dose.', '2024-11-01', 'PENDING'),
    (11, 'REGISTRATION', 'Follow up with Youssef El Fassi to schedule first dose.', '2024-11-01', 'PENDING')
]

cursor.executemany("""
INSERT INTO notifications(patient_id, notification_type, message, target_date, status)
VALUES (?, ?, ?, ?, ?)
""", notifications_data)
print(f"Inserted {len(notifications_data)} records into notifications")


# =======================================================
# --- PART 4: USER LOGINS TABLE (Created per Request) ---
# =======================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS user_logins (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL, -- Recommended for security
    role TEXT DEFAULT 'staff'     -- e.g., 'admin', 'doctor', 'staff'
);
""")
print("Created table: user_logins")

# INSERT Data into user_logins (10+ Records)
user_logins_data = [
    ('admin_rwanda', 'hashed_pass_01', 'admin'),
    ('doc_kigali', 'hashed_pass_02', 'doctor'),
    ('nurse_nairobi', 'hashed_pass_03', 'staff'),
    ('data_entry_lagos', 'hashed_pass_04', 'staff'),
    ('manager_cpt', 'hashed_pass_05', 'admin'),
    ('doctor_cairo', 'hashed_pass_06', 'doctor'),
    ('staff_accra', 'hashed_pass_07', 'staff'),
    ('intern_marra', 'hashed_pass_08', 'staff'),
    ('admin_dakar', 'hashed_pass_09', 'admin'),
    ('dr_didier', 'hashed_pass_10', 'doctor'),
    ('supervisor_general', 'hashed_pass_11', 'admin')

]

cursor.executemany("""
INSERT INTO user_logins(username, password_hash, role)
VALUES (?, ?, ?)
""", user_logins_data)
print(f"Inserted {len(user_logins_data)} records into user_logins")


conn.commit()

import mysql.connector

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# بيانات المواد والدكاترة (بناءً على الصورة)
subjects_data = {
    'د. اسلام سامي': ['software engineering', 'Digital Marketing'],
    'أ.د. إيهاب رشدي': ['Networks'],
    'د. مي عبدالستار': ['Introduction Artificial intelligence'],
    'أ.م.د. اسامة شتا': ['Data Science'],
    'د. مروه عبداللاه': ['Algorithm']
}

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database.")

    # 1. إنشاء جدول المواد (لو مش موجود) وربطه بجدول الدكاترة
    create_table_query = """
    CREATE TABLE IF NOT EXISTS subjects (
        id INT AUTO_INCREMENT PRIMARY KEY,
        subject_name VARCHAR(100) NOT NULL,
        doctor_id INT NOT NULL,
        FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """
    cursor.execute(create_table_query)
    print("[+] 'subjects' table is ready.")

    # 2. إدخال المواد وربطها بـ ID الدكتور
    count = 0
    for doctor_name, subjects in subjects_data.items():
        # البحث عن ID الدكتور بالاسم
        cursor.execute("SELECT id FROM users WHERE full_name = %s", (doctor_name,))
        result = cursor.fetchone()
        
        if result:
            doctor_id = result[0]
            for subject in subjects:
                # التأكد إن المادة مش متسجلة قبل كده لنفس الدكتور
                cursor.execute("SELECT id FROM subjects WHERE subject_name = %s AND doctor_id = %s", (subject, doctor_id))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO subjects (subject_name, doctor_id) VALUES (%s, %s)", (subject, doctor_id))
                    count += 1
                    print(f"  -> Added: '{subject}' for {doctor_name}")
                else:
                    print(f"  -> Skipped: '{subject}' (Already exists)")
        else:
            print(f"[-] Warning: Doctor '{doctor_name}' not found in the database!")

    conn.commit()
    print(f"\n[SUCCESS] Added {count} new subjects to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
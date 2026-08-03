import mysql.connector
from werkzeug.security import generate_password_hash

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# البيانات المستخرجة (الاسم، الإيميل، الباسورد، رقم كارت NFC)
students_data = [
    ('1816115419', 'مازن وجيه عبد الله', 'ai.znu.edu.eg@29212024100622', '29212024100622', 'الفرقة الثانية', 'AI'),
    ('1916560869', 'عمر محمد احمد عبدالرحمن خلف', 'ai.znu.edu.eg@29212024100606', '29212024100606', 'الفرقة الثانية', 'AI'),
    ('2023424328', 'مازن محمود زهران', 'ai.znu.edu.eg@29212024100621', '29212024100621', 'الفرقة الثانية', 'AI'),
    ('2014445896', 'كريم محمود المغاوري عبدالرازق', 'ai.znu.edu.eg@29212024100617', '29212024100617', 'الفرقة الثانية', 'AI'),
    ('2136237019', 'محمد احمد محمد عثمان امام', 'ai.znu.edu.eg@29212024100639', '29212024100639', 'الفرقة الثانية', 'AI'),
    ('2538772696', 'محمد احمد محمد الورداني', 'ai.znu.edu.eg@29212024100628', '29212024100628', 'الفرقة الثانية', 'AI'),
    ('2555954388', 'يوسف محمود نصر السيد', 'ai.znu.edu.eg@29212024100732', '29212024100732', 'الفرقة الثانية', 'AI')
]

try:
    # الاتصال بقاعدة البيانات
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database. Inserting students...")

    # جملة الإدخال
    insert_query = """
    INSERT INTO students (student_uid, full_name, email, password_hash, level, department)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    count = 0
    for uid, name, email, password, level, dept in students_data:
        # تشفير الباسورد عشان نظام تسجيل الدخول يشتغل صح
        hashed_pw = generate_password_hash(password)
        
        try:
            cursor.execute(insert_query, (uid, name, email, hashed_pw, level, dept))
            count += 1
            print(f"  -> Added: {name}")
        except mysql.connector.IntegrityError:
            print(f"  -> Skipped: {name} (Already exists)")

    conn.commit()
    print(f"\n[SUCCESS] Successfully added {count} students to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
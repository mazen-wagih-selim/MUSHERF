import mysql.connector
from werkzeug.security import generate_password_hash

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# البيانات المستخرجة (اسم المستخدم، الاسم بالكامل، الإيميل، الباسورد)
doctors_data = [
    ('islam.samy', 'د. اسلام سامي', 'islam.samy@ai.znu.edu.eg', 'doctor123'),
    ('ihab.rushdy', 'أ.د. إيهاب رشدي', 'ihab.rushdy@ai.znu.edu.eg', 'doctor123'),
    ('may.abdelstar', 'د. مي عبدالستار', 'may.abdelstar@ai.znu.edu.eg', 'doctor123'),
    ('osama.sheta', 'أ.م.د. اسامة شتا', 'osama.sheta@ai.znu.edu.eg', 'doctor123'),
    ('marwa.abdallah', 'د. مروه عبداللاه', 'marwa.abdallah@ai.znu.edu.eg', 'doctor123')
]

try:
    # الاتصال بقاعدة البيانات
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database. Inserting doctors...")

    # جملة الإدخال (تحديد الـ role كـ 'doctor')
    insert_query = """
    INSERT INTO users (username, full_name, email, password_hash, role)
    VALUES (%s, %s, %s, %s, 'doctor')
    """

    count = 0
    for username, full_name, email, password in doctors_data:
        # تشفير الباسورد 
        hashed_pw = generate_password_hash(password)
        
        try:
            cursor.execute(insert_query, (username, full_name, email, hashed_pw))
            count += 1
            print(f"  -> Added: {full_name} (Username: {username})")
        except mysql.connector.IntegrityError:
            print(f"  -> Skipped: {full_name} (Already exists or duplicate email/username)")

    conn.commit()
    print(f"\n[SUCCESS] Successfully added {count} doctors to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
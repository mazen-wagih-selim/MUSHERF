import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor()

# 1. إيقاف قيود المفاتيح الأجنبية مؤقتاً لتنظيف الجداول بسلاسة
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

# 2. حذف تقارير الحضور القديمة التي قد تكون مرتبطة بأي طلاب قدامى
cursor.execute("TRUNCATE TABLE attendance_records")

# 3. حذف الطلاب القدامى
cursor.execute("DELETE FROM users WHERE role = 'student'")

students_data = [
    ("مازن وجيه عبد الله", "29212024100622@ai.znu.edu.eg", "29212024100622@ai.znu.edu.eg", "29212024100622"),
    ("عمر محمد احمد احمد عبدالرحمن خلف", "29212024100606@ai.znu.edu.eg", "29212024100606@ai.znu.edu.eg", "29212024100606"),
    ("مازن محمود زهران", "29212024100621@ai.znu.edu.eg", "29212024100621@ai.znu.edu.eg", "29212024100621"),
    ("كريم محمود المغاوري عبدالرازق", "29212024100617@ai.znu.edu.eg", "29212024100617@ai.znu.edu.eg", "29212024100617"),
    ("محمد احمد محمد عثمان امام", "29212024100639@ai.znu.edu.eg", "29212024100639@ai.znu.edu.eg", "29212024100639"),
    ("محمد احمد محمدالورداني", "29212024100628@ai.znu.edu.eg", "29212024100628@ai.znu.edu.eg", "29212024100628"),
    ("يوسف محمود نصر السيد نصر", "29212024100732@ai.znu.edu.eg", "29212024100732@ai.znu.edu.eg", "29212024100732")
]

for name, email, _, uid in students_data:
    password = "123"
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role, nfc_uid) VALUES (%s, %s, %s, 'student', %s)",
        (name, email, password, uid)
    )

# 4. إعادة تفعيل قيود المفاتيح الأجنبية
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

db.commit()
print("تم إضافة الطلاب الـ 7 بنجاح!")
cursor.close()
db.close()

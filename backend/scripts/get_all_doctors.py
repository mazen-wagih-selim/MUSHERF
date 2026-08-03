import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

cursor.execute("""
    SELECT u.name, u.email, u.password_hash, 
           GROUP_CONCAT(DISTINCT s.subject SEPARATOR '، ') as subjects
    FROM users u
    LEFT JOIN schedule s ON u.id = s.doctor_id
    WHERE u.role = 'doctor' AND u.email != 'doctor@ai.znu.edu.eg'
    GROUP BY u.id
    ORDER BY u.name
""")
doctors = cursor.fetchall()

print("قائمة الدكاترة والمعيدين (مستقلين بكلمات مرور خاصة):\\n")

for idx, doc in enumerate(doctors, 1):
    subjects = doc['subjects'] if doc['subjects'] else 'لا يوجد مواد مسجلة'
    subjects = subjects.replace(" (سكشن)", "")
    
    print(f"{idx}. {doc['name']}")
    print(f"   البريد: {doc['email']}")
    print(f"   كلمة المرور: {doc['password_hash']}")
    print(f"   المواد: {subjects}\\n")

cursor.close()
db.close()

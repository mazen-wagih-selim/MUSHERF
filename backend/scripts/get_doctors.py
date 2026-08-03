import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)
cursor.execute("SELECT name, email FROM users WHERE role='doctor' ORDER BY id")
doctors = cursor.fetchall()

print("أسماء وحسابات الدكاترة والمعيدين:\n")
for idx, doc in enumerate(doctors, 1):
    print(f"{idx}. {doc['name']}")
    print(f"   البريد: {doc['email']}")
    print(f"   كلمة المرور: 123\n")

cursor.close()
db.close()

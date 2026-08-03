"""
migrate_schedule.py
يضيف جدول schedule في قاعدة البيانات ويدرج بيانات تجريبية للدكتور الموجود.
شغّله مرة واحدة:  venv\Scripts\python.exe migrate_schedule.py
"""
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

# ─── 1. إنشاء جدول schedule ───────────────────────────────────────────────
cursor.execute("""
CREATE TABLE IF NOT EXISTS schedule (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id    INT NOT NULL,
    subject      VARCHAR(100) NOT NULL,
    group_name   VARCHAR(50)  DEFAULT NULL,
    day_of_week  ENUM('sunday','monday','tuesday','wednesday','thursday',
                      'friday','saturday') NOT NULL,
    start_time   TIME NOT NULL,
    end_time     TIME NOT NULL,
    hall         VARCHAR(50)  DEFAULT NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
)
""")
db.commit()
print("✓ جدول schedule موجود (أو تم إنشاؤه)")

# ─── 2. اجلب id الدكتور الموجود ────────────────────────────────────────────
cursor.execute("SELECT id FROM users WHERE role='doctor' LIMIT 1")
doc = cursor.fetchone()
if not doc:
    print("✗ لا يوجد دكتور في قاعدة البيانات!")
    exit(1)

doctor_id = doc["id"]
print(f"✓ الدكتور id = {doctor_id}")

# ─── 3. هل يوجد بيانات بالفعل؟ ───────────────────────────────────────────
cursor.execute("SELECT COUNT(*) as cnt FROM schedule WHERE doctor_id=%s", (doctor_id,))
cnt = cursor.fetchone()["cnt"]
if cnt > 0:
    print(f"✓ يوجد بالفعل {cnt} محاضرات مسجّلة — لن نُضيف مجدداً")
    cursor.close()
    db.close()
    exit(0)

# ─── 4. إدراج بيانات تجريبية ───────────────────────────────────────────────
lectures = [
    # (subject, group_name, day_of_week, start_time, end_time, hall)
    ("برمجة متقدمة",        "A", "sunday",    "08:00", "10:00", "قاعة A1"),
    ("قواعد البيانات",      "A", "sunday",    "10:00", "12:00", "قاعة B2"),
    ("هندسة البرمجيات",    "A", "monday",    "08:00", "10:00", "قاعة A1"),
    ("شبكات الحاسب",       "A", "monday",    "10:00", "12:00", "قاعة C3"),
    ("ذكاء اصطناعي",       "A", "tuesday",   "09:00", "11:00", "قاعة D4"),
    ("أمن المعلومات",      "A", "wednesday", "08:00", "10:00", "قاعة A1"),
    ("برمجة متقدمة",        "B", "thursday",  "10:00", "12:00", "قاعة B2"),
]

cursor.executemany("""
    INSERT INTO schedule (doctor_id, subject, group_name, day_of_week,
                          start_time, end_time, hall)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
""", [(doctor_id, s, g, d, st, en, h) for s, g, d, st, en, h in lectures])
db.commit()
print(f"✓ تم إدراج {len(lectures)} محاضرات تجريبية")

cursor.close()
db.close()

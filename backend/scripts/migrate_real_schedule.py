import mysql.connector
import random
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

# تأمينات هيكل الجدول (كما فعلنا سابقاً)
try:
    cursor.execute("ALTER TABLE schedule ADD COLUMN doctor_name_text VARCHAR(150) DEFAULT NULL AFTER doctor_id")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule MODIFY COLUMN doctor_id INT NULL")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule ADD COLUMN slot_number TINYINT DEFAULT 1 AFTER day_of_week")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule MODIFY COLUMN day_of_week ENUM('saturday','sunday','monday','tuesday','wednesday','thursday','friday') NOT NULL")
    db.commit()
except: pass

# حذف السجلات القديمة لتجنب التكرار
cursor.execute("DELETE FROM schedule")
db.commit()

cursor.execute("DELETE FROM users WHERE role = 'doctor' AND email != 'doctor@ai.znu.edu.eg'")
db.commit()

SLOT_TIMES = {
    1: ("09:00", "10:30"),
    2: ("10:30", "12:00"),
    3: ("12:15", "13:45"),
    4: ("13:45", "15:15"),
}

# (subject, group_name, day_of_week, slot_number, hall, doctor_name)
lectures = [
    # ════════════ السبت ════════════
    ("التسويق الرقمي", "4,5,6", "saturday", 1, "مدرج (201) هـ", "د. إسلام سامي"),
    ("شبكات الحاسب", "4,5,6", "saturday", 2, "مدرج (302) هـ", "أ.د إيهاب رشدى"),
    
    # ════════════ الأحد ════════════
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "5", "sunday", 1, "معمل 5 هـ", "م. عاصم مصطفى / م. محمود عطيه"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "6", "sunday", 1, "معمل 6 هـ", "م.م احمد حسام / م. شروق أسامة"),
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "6", "sunday", 2, "معمل 5 هـ", "م. عاصم مصطفى / م. محمود عطيه"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "5", "sunday", 2, "معمل 6 هـ", "م.م احمد حسام / م. شروق أسامة"),
    ("مقدمة في علوم البيانات وتحليلها", "4,5,6", "sunday", 3, "مدرج (302) هـ", "أ.م.د. أسامة شتا"),
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "4", "sunday", 4, "معمل 1 هـ", "م. محمود عطيه / د. أميرة فوزي"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "5", "sunday", 4, "معمل 3 هـ", "م.م احمد حسام / م.م عمرو محمد"),

    # ════════════ الإثنين ════════════
    ("شبكات الحاسب (سكشن)", "5", "monday", 1, "معمل 4 هـ", "م. ساره طارق / م. ندى ناجي"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "6", "monday", 1, "معمل 2 هـ", "م.م محمد جمال / م.م هناء حمزة"),
    ("مقدمة في الذكاء الاصطناعي", "4,5,6", "monday", 2, "مدرج (202) هـ", "د. مي عبدالستار"),
    ("شبكات الحاسب (سكشن)", "4", "monday", 3, "معمل 4", "م. ساره طارق / م. ندى ناجي"),

    # ════════════ الثلاثاء ════════════
    ("تحليل وتصميم الخوارزميات", "4,5,6", "tuesday", 1, "مدرج (302) هـ", "د. مروه عبداللاه"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "4", "tuesday", 2, "معمل 2 هـ", "م.م محمد جمال / م.م محمد عماد"),
    ("شبكات الحاسب (سكشن)", "6", "tuesday", 2, "معمل 6 هـ", "م. ساره طارق / م. ندى ناجي"),
    ("ساعات مكتبية", "4", "tuesday", 3, "مكتبية", "د. مروه عبداللاه"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "5", "tuesday", 3, "معمل 2 هـ", "م.م محمد جمال / م.م محمد عماد"),

    # ════════════ الأربعاء ════════════
    ("هندسة البرمجيات (سكشن)", "4", "wednesday", 1, "معمل 6 هـ", "م. كريم احمد / م.م ريهام مدحت"),
    ("هندسة البرمجيات (سكشن)", "5", "wednesday", 1, "معمل 6 هـ", "م. كريم احمد / م. احمد يحيى"),
    ("هندسة البرمجيات", "4,5,6", "wednesday", 2, "مدرج (201) هـ", "د. إسلام سامي"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "4", "wednesday", 3, "معمل 2 هـ", "م.م احمد حسام / م.م آلاء المر"),
    ("هندسة البرمجيات (سكشن)", "5", "wednesday", 4, "معمل 5 هـ", "م. احمد يحيى / م.م ريهام مدحت"),
]

# خريطة أسماء لتوليد إيميلات أنيقة
DOCTOR_EMAILS = {
    "د. إسلام سامي": "islam.samy",
    "أ.د إيهاب رشدى": "ehab.roshdy",
    "أ.م.د. أسامة شتا": "osama.sheta",
    "م. عاصم مصطفى": "assem.mostafa",
    "م. محمود عطيه": "mahmoud.attia",
    "م.م احمد حسام": "ahmed.hossam",
    "م. شروق أسامة": "shorouk.osama",
    "د. أميرة فوزي": "amira.fawzy",
    "م.م عمرو محمد": "amr.mohamed",
    "م. ساره طارق": "sara.tarek",
    "م. ندى ناجي": "nada.nagy",
    "م.م محمد جمال": "mohamed.gamal",
    "م.م هناء حمزة": "hanaa.hamza",
    "د. مي عبدالستار": "mai.abdelsattar",
    "د. مروه عبداللاه": "marwa.abdellah",
    "م.م محمد عماد": "mohamed.emad",
    "م. كريم احمد": "kareem.ahmed",
    "م.م ريهام مدحت": "reham.medhat",
    "م. احمد يحيى": "ahmed.yahia",
    "م.م آلاء المر": "alaa.elmor",
}

import random

unique_doctors = set()
for _, _, _, _, _, doc_str in lectures:
    for name in doc_str.split(" / "):
        unique_doctors.add(name.strip())

doctor_map = {}

for idx, doc_name in enumerate(sorted(unique_doctors), 1):
    prefix = DOCTOR_EMAILS.get(doc_name, f"doctor{idx}")
    email = f"{prefix}@ai.znu.edu.eg"
    password = str(random.randint(1000, 9999))
    
    cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
    row = cursor.fetchone()
    if row:
        doctor_map[doc_name] = row["id"]
        # تحديث الباسوورد
        cursor.execute("UPDATE users SET password_hash = %s WHERE id = %s", (password, row["id"]))
    else:
        cursor.execute("INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, 'doctor')", 
                       (doc_name, email, password))
        doctor_map[doc_name] = cursor.lastrowid

db.commit()

# إدراج الجدول مكرراً لكل دكتور مساهم في نفس السكشن
inserted = 0
for subject, group_name, day, slot, hall, doc_str in lectures:
    start_time, end_time = SLOT_TIMES[slot]
    for doc_name in doc_str.split(" / "):
        doc_name = doc_name.strip()
        doc_id = doctor_map[doc_name]
        cursor.execute("""
            INSERT INTO schedule
                (doctor_id, doctor_name_text, subject, group_name, day_of_week, slot_number, start_time, end_time, hall)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (doc_id, doc_name, subject, group_name, day, slot, start_time, end_time, hall))
        inserted += 1

db.commit()

cursor.close()
db.close()
print(f"✅ Success! Created {len(unique_doctors)} individual doctors and mapped {inserted} personal schedule slots.")

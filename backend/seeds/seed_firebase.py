import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db
from werkzeug.security import generate_password_hash

# ===== الدكاترة الـ 5 =====
doctors = [
    {"id": "1", "email": "may.abdelstar@ai.znu.edu.eg",
     "full_name": "د. مي عبدالستار", "role": "doctor", "password": "doctor123"},
    {"id": "2", "email": "ihab.rushdy@ai.znu.edu.eg",
     "full_name": "د. إيهاب رشدي", "role": "doctor", "password": "doctor123"},
    {"id": "3", "email": "islam.samy@ai.znu.edu.eg",
     "full_name": "د. إسلام سامي", "role": "doctor", "password": "doctor123"},
    {"id": "4", "email": "osama.sheta@ai.znu.edu.eg",
     "full_name": "د. أسامة شتا", "role": "doctor", "password": "doctor123"},
    {"id": "5", "email": "marwa.abdallah@ai.znu.edu.eg",
     "full_name": "د. مروة عبدالله", "role": "doctor", "password": "doctor123"},
]

# ===== الطلاب الـ 7 =====
students = [
    {"email": "ai.znu.edu.eg@29212024100622",
     "full_name": "مازن وجيه عبد الله",
     "password": "123456", "nfc_card_id": "1816115419"},
    {"email": "ai.znu.edu.eg@29212024100606",
     "full_name": "عمر محمد احمد عبدالرحمن خلف",
     "password": "123456", "nfc_card_id": "1916560869"},
    {"email": "ai.znu.edu.eg@29212024100621",
     "full_name": "مازن محمود زهران",
     "password": "123456", "nfc_card_id": "2023424328"},
    {"email": "ai.znu.edu.eg@29212024100617",
     "full_name": "كريم محمود المغاوري عبدالرازق",
     "password": "123456", "nfc_card_id": "2014445896"},
    {"email": "ai.znu.edu.eg@29212024100639",
     "full_name": "محمد احمد محمد عثمان امام",
     "password": "123456", "nfc_card_id": "2136237019"},
    {"email": "ai.znu.edu.eg@29212024100628",
     "full_name": "محمد احمد محمد الورداني",
     "password": "123456", "nfc_card_id": "2538772696"},
    {"email": "ai.znu.edu.eg@29212024100732",
     "full_name": "يوسف محمود نصر السيد",
     "password": "123456", "nfc_card_id": "2555954388"},
]

# ===== إضافة الدكاترة =====
print("Adding doctors...")
for doc in doctors:
    pw = doc.pop("password")
    doc["password_hash"] = generate_password_hash(pw)
    db.collection("doctors").document(doc["id"]).set(doc)
    print(f"✅ Doctor: {doc['email']}")

# ===== إضافة الطلاب =====
print("\nAdding students...")
for i, student in enumerate(students, 1):
    pw = student.pop("password")
    student["password_hash"] = generate_password_hash(pw)
    student["level"] = "الفرقة الثانية"
    db.collection("students").document(str(i)).set(student)
    print(f"✅ Student: {student['email']}")

print("\n✅ Done!")
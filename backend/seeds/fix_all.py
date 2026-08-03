import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db
from werkzeug.security import generate_password_hash

print("🔥 Fixing everything...")

# 1. حذف كل الداتا القديمة
for col in ['students','doctors','subjects','users','gate_attendance']:
    for doc in db.collection(col).stream():
        doc.reference.delete()
print("✅ Deleted all old data")

# 2. الدكاترة
doctors = [
    {"id":"1","email":"may.abdelstar@ai.znu.edu.eg","full_name":"د. مي عبدالستار","role":"doctor"},
    {"id":"2","email":"ihab.rushdy@ai.znu.edu.eg","full_name":"أ.د. إيهاب رشدي","role":"doctor"},
    {"id":"3","email":"islam.samy@ai.znu.edu.eg","full_name":"د. إسلام سامي","role":"doctor"},
    {"id":"4","email":"osama.sheta@ai.znu.edu.eg","full_name":"أ.م.د. أسامة شتا","role":"doctor"},
    {"id":"5","email":"marwa.abdallah@ai.znu.edu.eg","full_name":"د. مروة عبدالله","role":"doctor"},
]
for d in doctors:
    d["password_hash"] = generate_password_hash("doctor123")
    db.collection('doctors').document(d['id']).set(d)
    print(f"✅ Doctor: {d['full_name']}")

# 3. الطلاب — card_id و nfc_card_id الاتنين موجودين
students = [
    {"email":"ai.znu.edu.eg@29212024100622","full_name":"مازن وجيه عبد الله","card_id":"1816115419","nfc_card_id":"1816115419","student_uid":"29212024100622"},
    {"email":"ai.znu.edu.eg@29212024100606","full_name":"عمر محمد احمد عبدالرحمن خلف","card_id":"1916560869","nfc_card_id":"1916560869","student_uid":"29212024100606"},
    {"email":"ai.znu.edu.eg@29212024100621","full_name":"مازن محمود زهران","card_id":"2023424328","nfc_card_id":"2023424328","student_uid":"29212024100621"},
    {"email":"ai.znu.edu.eg@29212024100617","full_name":"كريم محمود المغاوري عبدالرازق","card_id":"2014445896","nfc_card_id":"2014445896","student_uid":"29212024100617"},
    {"email":"ai.znu.edu.eg@29212024100639","full_name":"محمد احمد محمد عثمان امام","card_id":"2136237019","nfc_card_id":"2136237019","student_uid":"29212024100639"},
    {"email":"ai.znu.edu.eg@29212024100628","full_name":"محمد احمد محمد الورداني","card_id":"2538772696","nfc_card_id":"2538772696","student_uid":"29212024100628"},
    {"email":"ai.znu.edu.eg@29212024100732","full_name":"يوسف محمود نصر السيد","card_id":"2555954388","nfc_card_id":"2555954388","student_uid":"29212024100732"},
]
for i, s in enumerate(students, 1):
    s["password_hash"] = generate_password_hash("123456")
    s["level"] = "الفرقة الثانية"
    s["department"] = "AI"
    db.collection('students').document(str(i)).set(s)
    print(f"✅ Student: {s['full_name']}")

# 4. المواد
subjects = [
    {"id":"1","subject_name":"Introduction Artificial intelligence","doctor_id":"1","doctor_email":"may.abdelstar@ai.znu.edu.eg","doctor_name":"د. مي عبدالستار","level":"الفرقة الثانية"},
    {"id":"2","subject_name":"Networks","doctor_id":"2","doctor_email":"ihab.rushdy@ai.znu.edu.eg","doctor_name":"أ.د. إيهاب رشدي","level":"الفرقة الثانية"},
    {"id":"3","subject_name":"software engineering","doctor_id":"3","doctor_email":"islam.samy@ai.znu.edu.eg","doctor_name":"د. إسلام سامي","level":"الفرقة الثانية"},
    {"id":"4","subject_name":"Digital Marketing","doctor_id":"3","doctor_email":"islam.samy@ai.znu.edu.eg","doctor_name":"د. إسلام سامي","level":"الفرقة الثانية"},
    {"id":"5","subject_name":"Data Science","doctor_id":"4","doctor_email":"osama.sheta@ai.znu.edu.eg","doctor_name":"أ.م.د. أسامة شتا","level":"الفرقة الثانية"},
    {"id":"6","subject_name":"Algorithm","doctor_id":"5","doctor_email":"marwa.abdallah@ai.znu.edu.eg","doctor_name":"د. مروة عبدالله","level":"الفرقة الثانية"},
]
for s in subjects:
    db.collection('subjects').document(s['id']).set(s)
    print(f"✅ {s['subject_name']} → {s['doctor_name']}")

print("\n🎉 ALL DONE! Ready for competition!")
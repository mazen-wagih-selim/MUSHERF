import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db

# ===== حذف المواد القديمة =====
print("Deleting old subjects...")
old_subjects = db.collection('subjects').stream()
for s in old_subjects:
    s.reference.delete()
    print(f"❌ Deleted: {s.id}")

# ===== المواد الصح =====
subjects = [
    {
        "id": "1",
        "subject_name": "Introduction Artificial intelligence",
        "doctor_id": "1",
        "doctor_name": "د. مي عبدالستار",
        "doctor_email": "may.abdelstar@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "2",
        "subject_name": "Networks",
        "doctor_id": "2",
        "doctor_name": "د. إيهاب رشدي",
        "doctor_email": "ihab.rushdy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "3",
        "subject_name": "software engineering",
        "doctor_id": "3",
        "doctor_name": "د. إسلام سامي",
        "doctor_email": "islam.samy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "4",
        "subject_name": "Digital Marketing",
        "doctor_id": "3",
        "doctor_name": "د. إسلام سامي",
        "doctor_email": "islam.samy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "5",
        "subject_name": "Data Science",
        "doctor_id": "4",
        "doctor_name": "د. أسامة شتا",
        "doctor_email": "osama.sheta@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "6",
        "subject_name": "Algorithm",
        "doctor_id": "5",
        "doctor_name": "د. مروة عبدالله",
        "doctor_email": "marwa.abdallah@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
]

# ===== إضافة المواد =====
print("\nAdding subjects...")
for subject in subjects:
    db.collection('subjects').document(subject['id']).set(subject)
    print(f"✅ {subject['subject_name']} → {subject['doctor_name']}")

print("\n✅ Done!")
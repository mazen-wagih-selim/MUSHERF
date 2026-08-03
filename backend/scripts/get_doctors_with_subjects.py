import os
from migrate_real_schedule import lectures, DOCTOR_EMAILS

# Aggregate subjects per doctor
doc_subjects = {}
for subject, group, day, slot, hall, doc_name in lectures:
    if doc_name not in doc_subjects:
        doc_subjects[doc_name] = set()
    
    # Clean up subject names slightly for display
    clean_subj = subject.replace(" (سكشن)", "")
    doc_subjects[doc_name].add(clean_subj)

print("قائمة الدكاترة والمواد التي يدرسونها:\n")

for idx, doc_name in enumerate(sorted(doc_subjects.keys()), 1):
    prefix = DOCTOR_EMAILS.get(doc_name, f"doctor{idx}")
    email = f"{prefix}@ai.znu.edu.eg"
    subjects = "، ".join(sorted(doc_subjects[doc_name]))
    
    print(f"{idx}. {doc_name}")
    print(f"   البريد: {email}")
    print(f"   كلمة المرور: 123")
    print(f"   المواد: {subjects}\n")
    

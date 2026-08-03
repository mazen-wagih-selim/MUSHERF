import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from werkzeug.security import generate_password_hash
from config import db  # Firebase

students = [
    ('ai.znu.edu.eg@29212024100622', '29212024100622'),
    ('ai.znu.edu.eg@29212024100606', '29212024100606'),
    ('ai.znu.edu.eg@29212024100621', '29212024100621'),
    ('ai.znu.edu.eg@29212024100617', '29212024100617'),
    ('ai.znu.edu.eg@29212024100639', '29212024100639'),
    ('ai.znu.edu.eg@29212024100628', '29212024100628'),
    ('ai.znu.edu.eg@29212024100732', '29212024100732'),
]

students_ref = db.collection('students')

for email, pw in students:
    h = generate_password_hash(pw)

    # ابحث عن الطالب بالإيميل
    results = students_ref.where('email', '==', email).get()

    if results:
        for doc in results:
            doc.reference.update({'password_hash': h})
            print(f'✅ Updated: {email}')
    else:
        print(f'❌ Not found: {email}')

print('Done!')

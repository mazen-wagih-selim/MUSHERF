import firebase_admin
from firebase_admin import credentials, firestore

service_account = {
    "type": "service_account",
    "project_id": "musherf-e372a",
    "private_key_id": "5aad1da5b82b1e6d4dbb4f7abdd793fc5be0cfcc",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCsAwDISYCuKeKt\nGL/sLqWqaobi6HXygneZyEgiYKTxTzU/4vUbyrmTv7AjNN9Vbvmt3LAQuSOOoTZi\nrP+4rovSZZ1cFXjsn+FeZUKJMQOsu9lz+aDoS70UW/SRrnkDNDiVcarYEOqdSOG9\nSq7e2+7Cb6vT5CGvJEdQjDfDvfbsV0HbLkBTUWIDXde8BK8CWY1h/EVjUyhS+9D4\nqYVo4AwANArjEzvXGtgtgN2OjbhwY4KDvTa2kAU4O1xlPCQJ3wyjvFXUlZZY8iFx\nNTIawLfoEWimpKpP9xJzEDpDIF/jdA6+NrB0tSVSECTvNrhx7CQ6Ap2vD9zZaYVT\nf3WZsyJtAgMBAAECggEAASwa0yGlp4F7b34oXMA2iyw+dSsce3Wpsnl6grzsIpxs\naL8PvAzC+HwtpJtMDoFiwel3buWfY1xrpjNnld/dQ0e/x6chDW5kojmcjKnLMXGA\ncxf9svbcY6AMWuMO8qnU3Qq4btgRhMd0/diEKJiWroOBm3TMreDeScRENILYL4vj\n2kgrnKiL+8MNxDRyArDPVoct9Eg5Ae5+Pcs6p+3SF0qFIsth5MhqEB9miJJlKfgP\n6tXF2rnJ3z061TjScMBcxcuzTNy7QpfZvKicTMRefP3yrPb5sAnHFU+cRSAYTao6\nSxJxQiFw8a6eKJ4zTfPln7sM22/j5q3P39JRcVAmEQKBgQDjCv/WH0/T9qRWKzHh\nwT4L+8BdST3aXj6NInfwbNunlNQnERYlExnjEZZjaeqG8NjMX71Z1WzfiZuv31zr\ngrS4M6QhfY/0bwlNrmlSUrHO2TbQ+2nYCpizczl0njEPpu2LIoUaWlRIVlJawayg\nomUnCOnm9dCgUnJHZJFzBNr5sQKBgQDB8zjmtC6fjLSZwVWIhc2jf/tJzO0S0HpH\nhhAvU57PLk7fGAECtuM6cM3a+c7vg77mWGMTlkMJTaYLw+OOhW25OnZ4NxkD4cLP\nJypq9OgvHrsIfj/wtL0RoMCM3sIpQ6r23jcFsYXR4Rn/64zSJg4XEB4zHJnm7O+s\nZi9gmKFnfQKBgQDfNwEv0rj4+5O14+G2wfXuciQ9krRs7BszRqAEkAGkUH4DqpjK\n+myJAdGJC6i34jJDPB09JMdVPkUCM+d245opPxwukPPmrQPIi6CgfwyxAH0UGRmG\nfWSDiNUEAkLZ0JPaJqYVspkKRVPSRnchtoccSXcsyp/B/0y7Q/R70Fo5AQKBgGa0\ntxAsoHfrGgRGBlZqjNAlSNv3AiAxeF+B1fZJ8NJD8o5fdsGKOeBLtidcnEHn4WK3\nsZfAvbUigmi+jjV94PHyzKOygbO1jOUIF4VWNdImEuNXf+Kmw2yfVPgESotxgwqB\n+F8yd+wBqTQF96edcV6zMVrdrX5FQFJqNnKPwQE9AoGBAIEqaxNk0RUBteP20nYx\nxF4TC4u7EV5/EaS40JvIzatD1iE3BoWdaZDnC5AeEtqTxcMhUgu5Dq6m++uXxO5k\n3LMHokQvm6uq4f7q1B7yqQdoeUpfnStXOwbr+UmhC4J0WBcZuqvd+rec4LVHWHU5\nriZMM92aQ77WLVqiR5FlFBhl\n-----END PRIVATE KEY-----\n",
    "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
    "client_id": "101285955398058967152",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}

cred = credentials.Certificate(service_account)
firebase_admin.initialize_app(cred)
db = firestore.client()

students = [
    {"student_uid": "1816115419", "full_name": "مازن وجيه عبد الله",            "card_id": "29212024100622", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "1916560869", "full_name": "عمر محمد احمد عبدالرحمن خلف",  "card_id": "29212024100606", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2014445896", "full_name": "كريم محمود المغاوري عبدالرازق", "card_id": "29212024100617", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2023424328", "full_name": "مازن محمود زهران",              "card_id": "29212024100621", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2136237019", "full_name": "محمد احمد محمد عثمان امام",    "card_id": "29212024100639", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2538772696", "full_name": "محمد احمد محمد الورداني",      "card_id": "29212024100628", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2555954388", "full_name": "يوسف محمود نصر السيد",         "card_id": "29212024100732", "department": "الفرقة الثانية", "level": 2},
]

users = [
    {"id": "1", "username": "doctor1",        "email": "doctor@znu.edu.eg",            "role": "doctor", "full_name": "محمد أحمد"},
    {"id": "2", "username": "islam.samy",     "email": "islam.samy@ai.znu.edu.eg",     "role": "doctor", "full_name": "اسلام سامي"},
    {"id": "3", "username": "ihab.rushdy",    "email": "ihab.rushdy@ai.znu.edu.eg",    "role": "doctor", "full_name": "إيهاب رشدي"},
    {"id": "4", "username": "may.abdelstar",  "email": "may.abdelstar@ai.znu.edu.eg",  "role": "doctor", "full_name": "مي عبدالستار"},
    {"id": "5", "username": "osama.sheta",    "email": "osama.sheta@ai.znu.edu.eg",    "role": "doctor", "full_name": "اسامة شتا"},
    {"id": "6", "username": "marwa.abdallah", "email": "marwa.abdallah@ai.znu.edu.eg", "role": "doctor", "full_name": "مروة عبدالله"},
]

subjects = [
    {"id": "1", "subject_name": "software engineering",                 "doctor_id": "1", "level": 2},
    {"id": "2", "subject_name": "Digital Marketing",                    "doctor_id": "2", "level": 2},
    {"id": "3", "subject_name": "Networks",                             "doctor_id": "2", "level": 3},
    {"id": "4", "subject_name": "Introduction Artificial intelligence", "doctor_id": "3", "level": 4},
    {"id": "5", "subject_name": "Data Science",                        "doctor_id": "4", "level": 5},
    {"id": "6", "subject_name": "Algorithm",                           "doctor_id": "5", "level": 2},
]

def upload_collection(collection_name, data, id_field):
    print(f"\n📤 Uploading {collection_name}...")
    for doc in data:
        doc_id = str(doc[id_field])
        db.collection(collection_name).document(doc_id).set(doc)
        print(f"  ✅ {doc_id} - {doc.get('full_name', doc.get('subject_name', ''))}")
    print(f"  Done! {len(data)} records.")

upload_collection('students', students, 'student_uid')
upload_collection('users',    users,    'id')
upload_collection('subjects', subjects, 'id')

print("\n🎉 Migration complete!")
print("  ✅ 7 students")
print("  ✅ 6 users")
print("  ✅ 6 subjects")

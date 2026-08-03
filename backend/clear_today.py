"""
امسح سجلات الحضور والبوابة بتاعة النهارده بس
"""

import firebase_admin
from firebase_admin import credentials, firestore
from datetime import date

service_account = {
    "type": "service_account",
    "project_id": "musherf-e372a",
    "private_key_id": "81a734e2ff5f54b44acbbb201e48713e3ae3c757",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC38JEYNYMZt8ue\ntpeyLuhkG4KTnNmH7LKw6uMQR0t3jCLbmawJv6WREU3O5meHzk+AF11YwQVeEJyG\nW1tIse2v+PGeW0nmkkfOXmH5YCdpDKaHwkadnMCC4VOcXAI2HGiTj0cJejEwtem6\n/iA9brxkUaz8ABOWmcYSja7cxrvxLIrRab77mEmdUB+lIgzJgc41ML/8Wa8ovuC5\nxKvU7TXJTNJcP4kcGdWtKK88FHGk+efFHGW7WJThCV4pewPyMg/ZmHxF5rgTEtze\nQ+uYwnU5jChe89qgfnAz87P43vZQETcTW1MKHORXPvF8tZnBGbGWLxonoLJhh0Tc\ndvCvxmDfAgMBAAECggEACbtKkeioNQDKXxfzUqlfVjHhE1o7EBFFKvhiZwa+nBE9\nTuJZ0xzhRO7mGko1CV8FnxXytF1nS/YTsfASFk3Y8MnPpBHZs784LqzuVg6bnIKK\nKlNBqoO+k64Zia48gmG3uVwyj/J3uRyxbwPpmhZ1FSxVEJ1twTawNLnA70v8aY1b\naJFuyahLKpTFSdnRY3IOERzLQ/YhfKGFlkdyO2uyuvFV3BghNI9S6mzcXwUZuY/f\nzy4rzrW8WvgjjzEHCU/gLv6wBD6CSdZmTGEfw0W7Klro6LAd8MpEsoAMUklgJYhZ\nV3x9QI2k/cVcFyIDICWXA1hdYn31n8QU2Rz2oBZEEQKBgQDloVMRkwJopZX9ssZ4\nCy/brwKJNltFFq+8+7qXkAAZD83jjfQFutufdBvWkQU7JZBoGh59z83/li9OV61S\nNUm4t5+rwdcA5lfxVyfNjQuBHdsw7n1I0o5bwszmAujkO5BfgmdVnvDrnMj7xxVk\npkyn4I8nkOtzz0pQW8GGppu/KwKBgQDNEAhaMXno0+YMMbjpXCopz9m46HGuoPj5\nVAnxZ+Dk6NeFanmWOtxM1X3yhKgWpt4zGaSLqd1YDum5b7YZt6wIQ97M2ppVJkfU\noa7JTn8BfXBxSq8UE1MNce7tSkAd4BhhDbE9k1HCCZUtJUCNJl1E5yNdI4eCXoc7\n4kd5HlCrHQKBgQCUi26sMLhfL7a+nhaLc1krOKRgVLxoDgvzKbiD8RBPJg0fRiX0\nSvNly/tyKvACWgN3hGXzJylwTBwgBtHFG1msV4S/3C4Uk+2R3rqN2s71YHX5yl1b\nbXHP5E0eAgXcFrgHQNlN5vqcwBi33wp0yKtP8hFJHBNkIFVHdIPVchPQbwKBgFtj\nNMW1XQZFQTXYBveBCo1dw0Mj3F4eATdkm5XJXLHHjx03SX6JNtrLHnkxY5PMxCPz\n3qAbkLiI1OK+hWJKt9FrJeUX20XtbH+3mqS+Zd2tIKpsxT/mKNJKH1gDCjYGQ/ck\n2gN+HyahjKj0/CKroU9uzxTYG7EfHZezjXTN7NeFAoGBAMUa2S39ykOehQm8747S\nDa0WZ9sgRfK8v/8oXtPSzlODGvAUQ86ZUJVtXdV+yG+HUee/rA2sv1TjkgVGYkTg\na0ysUpDGn+Wb7PuYjznZFgMGAccP+CC/1KT2c4kF+8FhICNSYlVicoGIU/wWaytA\nOEGa02+sby8TLC8UK2biTvJg\n-----END PRIVATE KEY-----\n",
    "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
    "client_id": "101285955398058967152",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}

if not firebase_admin._apps:
    cred = credentials.Certificate(service_account)
    firebase_admin.initialize_app(cred)

db = firestore.client()
today = date.today().isoformat()
print(f"حذف سجلات يوم: {today}")

# ── 1. attendance_records بتاعة النهارده ──
docs = db.collection('attendance_records').stream()
count = 0
for doc in docs:
    d = doc.to_dict()
    scanned = d.get('scanned_at', '')
    if hasattr(scanned, 'isoformat'):
        scanned = scanned.isoformat()
    if str(scanned).startswith(today):
        doc.reference.delete()
        count += 1
print(f"✅ attendance_records: تم حذف {count} سجل")

# ── 2. gate_attendance بتاعة النهارده ──
docs2 = db.collection('gate_attendance') \
           .where('entry_date', '==', today) \
           .stream()
count2 = 0
for doc in docs2:
    doc.reference.delete()
    count2 += 1
print(f"✅ gate_attendance: تم حذف {count2} سجل")

# ── 3. gate_violations بتاعة النهارده ──
docs3 = db.collection('gate_violations') \
           .where('attempt_time', '>=', today) \
           .stream()
count3 = 0
for doc in docs3:
    d = doc.to_dict()
    if d.get('attempt_time', '').startswith(today):
        doc.reference.delete()
        count3 += 1
print(f"✅ gate_violations: تم حذف {count3} سجل")

print("\n🎉 تم! يمكنك الآن تسجيل الحضور من أول وجديد.")

"""
==========================================
Mushref System -- Attendance Model (Firebase)
==========================================
"""

import logging
from config import db
from google.cloud.firestore_v1 import FieldFilter
import time
import threading

logger = logging.getLogger(__name__)

# Caching for ultra-low latency & concurrency control
NFC_DEBOUNCE_CACHE = {}
SESSION_CACHE = {}
scan_lock = threading.Lock()

def get_db():
    """Returns Firestore client — للتوافق مع الكود القديم"""
    return db


def record_attendance(nfc_uid, session_id):
    from config import Config
    _test_mode = getattr(Config, 'TEST_MODE', False)
    
    now_ts = time.time()
    cache_key = (str(nfc_uid), str(session_id))
    
    # 1. Ultra-low Latency Debounce & Concurrency Lock
    with scan_lock:
        last_scan = NFC_DEBOUNCE_CACHE.get(cache_key, 0)
        if now_ts - last_scan < 4.0: # 4 seconds debounce
            return {
                "success": False,
                "message": "تم التقاط الكارت، يرجى الانتظار لحظات...",
                "duplicate": True,
                "student_name": None,
                "student_photo": None,
                "http_status": 429
            }
        NFC_DEBOUNCE_CACHE[cache_key] = now_ts

    if _test_mode:
        logger.warning(f"[TEST_MODE] Duplicate checks DISABLED | NFC: {nfc_uid}")

    try:
        students = db.collection('students')\
                     .where(filter=FieldFilter('nfc_card_id_2', '==', nfc_uid))\
                     .limit(1).stream()
        student_list = list(students)

        if not student_list:
            return {
                "success": False,
                "message": "البطاقة غير مسجلة في النظام",
                "student_name": None,
                "student_photo": None
            }

        student_doc = student_list[0]
        student = student_doc.to_dict()
        student_id = student_doc.id

        from utils.gate_helpers import check_gate_today
        if not check_gate_today(student_id):
            db.collection('gate_violations').add({
                "student_id": student_id,
                "student_name": student.get("full_name"),
                "session_id": session_id
            })
            return {
                "success": False,
                "error": "gate_not_passed",
                "message": "لم تقم بالمرور على بوابة الجامعة اليوم",
                "student_name": student.get("full_name"),
                "student_photo": None,
                "http_status": 403
            }

        session = None
        with scan_lock:
            cached_sess = SESSION_CACHE.get(str(session_id))
            if cached_sess and (now_ts - cached_sess['time']) < 300: # 5 mins TTL
                session = cached_sess['data']
        
        if not session:
            session_doc = db.collection('sessions').document(str(session_id)).get()
            if not session_doc.exists:
                return {
                    "success": False,
                    "message": "الجلسة غير موجودة",
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
            session = session_doc.to_dict()
            with scan_lock:
                SESSION_CACHE[str(session_id)] = {"data": session, "time": now_ts}

        if session.get("status") != "active":
            return {
                "success": False,
                "message": "الجلسة منتهية — لا يمكن تسجيل الحضور",
                "student_name": student.get("full_name"),
                "student_photo": None
            }

        if not _test_mode:
            existing = db.collection('attendance_records')\
                         .where(filter=FieldFilter('student_id', '==', student_id))\
                         .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                         .limit(1).stream()
            if list(existing):
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره مسبقاً في هذه الجلسة",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
        else:
            old = db.collection('attendance_records')\
                    .where(filter=FieldFilter('student_id', '==', student_id))\
                    .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                    .stream()
            for doc in old:
                doc.reference.delete()

        if not _test_mode:
            week_existing = db.collection('attendance_records')\
                              .where(filter=FieldFilter('student_id', '==', student_id))\
                              .where(filter=FieldFilter('subject_name', '==', session.get('subject_name')))\
                              .where(filter=FieldFilter('week_number', '==', session.get('week_number')))\
                              .limit(1).stream()
            if list(week_existing):
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره في مادة «{session['subject_name']}» هذا الأسبوع",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }

        from datetime import datetime
        db.collection('attendance_records').add({
            "student_id": student_id,
            "session_id": str(session_id),
            "subject_name": session.get("subject_name"),
            "week_number": session.get("week_number"),
            "status": "present",
            "scanned_at": datetime.utcnow().isoformat()
        })

        logger.info(f"[ATTENDANCE] {student['full_name']} -> session {session_id}")

        return {
            "success": True,
            "message": f"تم تسجيل حضور {student['full_name']}",
            "student_name": student.get("full_name"),
            "student_photo": None
        }

    except Exception as e:
        logger.error(f"[ATTENDANCE ERROR] {e}")
        return {
            "success": False,
            "message": "حدث خطأ أثناء تسجيل الحضور",
            "student_name": None,
            "student_photo": None
        }

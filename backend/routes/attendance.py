"""
==========================================
Mushref System -- Attendance Model (Firebase)
==========================================
"""

import logging
from datetime import datetime
from config import db
from google.cloud.firestore_v1 import FieldFilter

logger = logging.getLogger(__name__)


def record_attendance(nfc_uid, session_id):
    """
    Record student attendance via NFC card scan.
    """
    from config import Config
    _test_mode = getattr(Config, 'TEST_MODE', False)

    if _test_mode:
        logger.warning(f"[TEST_MODE] Duplicate checks DISABLED | NFC: {nfc_uid}")

    try:
        # Step 1: Find student by NFC — بندور بـ nfc_card_id و card_id الاتنين
        student_list = list(
            db.collection('students')
              .where(filter=FieldFilter('nfc_card_id', '==', nfc_uid))
              .limit(1).stream()
        )
        if not student_list:
            student_list = list(
                db.collection('students')
                  .where(filter=FieldFilter('card_id', '==', nfc_uid))
                  .limit(1).stream()
            )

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

        # Step 2: Gate Validation
        try:
            from utils.gate_helpers import check_gate_today
            if not check_gate_today(student_id):
                db.collection('gate_violations').add({
                    "student_id": student_id,
                    "student_name": student.get("full_name"),
                    "session_id": session_id,
                    "attempt_time": datetime.utcnow().isoformat()
                })
                return {
                    "success": False,
                    "error": "gate_not_passed",
                    "message": "لم تقم بالمرور على بوابة الجامعة اليوم",
                    "student_name": student.get("full_name"),
                    "student_photo": None,
                    "http_status": 403
                }
        except Exception as gate_err:
            logger.warning(f"[GATE CHECK SKIPPED] {gate_err}")

        # Step 3: Get session details
        try:
            session_doc = db.collection('sessions').document(str(session_id)).get()
        except Exception as e:
            logger.error(f"[SESSION FETCH ERROR] {e}")
            return {"success": False, "message": "خطأ في جلب بيانات الجلسة", "student_name": None, "student_photo": None}

        if not session_doc.exists:
            return {"success": False, "message": "الجلسة غير موجودة", "student_name": student.get("full_name"), "student_photo": None}

        session = session_doc.to_dict()

        # Step 4: Reject if session not active
        if session.get("status") != "active":
            return {"success": False, "message": "الجلسة منتهية — لا يمكن تسجيل الحضور", "student_name": student.get("full_name"), "student_photo": None}

        # Step 5: Check duplicate
        if not _test_mode:
            existing = list(
                db.collection('attendance_records')
                  .where(filter=FieldFilter('student_id', '==', student_id))
                  .where(filter=FieldFilter('session_id', '==', str(session_id)))
                  .limit(1).stream()
            )
            if existing:
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره مسبقاً في هذه الجلسة",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
        else:
            for doc in db.collection('attendance_records')\
                         .where(filter=FieldFilter('student_id', '==', student_id))\
                         .where(filter=FieldFilter('session_id', '==', str(session_id))).stream():
                doc.reference.delete()

        # Step 6: Check same subject + same week
        if not _test_mode:
            week_existing = list(
                db.collection('attendance_records')
                  .where(filter=FieldFilter('student_id', '==', student_id))
                  .where(filter=FieldFilter('subject_name', '==', session.get('subject_name')))
                  .where(filter=FieldFilter('week_number', '==', session.get('week_number')))
                  .limit(1).stream()
            )
            if week_existing:
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره في مادة «{session['subject_name']}» هذا الأسبوع",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }

        # Step 7: Record attendance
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
        return {"success": False, "message": "حدث خطأ أثناء تسجيل الحضور", "student_name": None, "student_photo": None}

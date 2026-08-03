"""
Shared utility functions for the Gate System (Firebase version).
"""
from datetime import date
from config import db
from google.cloud.firestore_v1 import FieldFilter

SEMESTER_START = date(2026, 4, 29)
SEMESTER_WEEKS = 14

STUDY_DAYS = {
    5: "السبت",
    6: "الأحد",
    0: "الاثنين",
    1: "الثلاثاء",
    2: "الأربعاء",
    3: "الخميس",
}


def get_week_number(entry_date: date) -> int:
    if entry_date < SEMESTER_START:
        return -1
    week = (entry_date - SEMESTER_START).days // 7 + 1
    return week if week <= SEMESTER_WEEKS else -1


def get_day_name(entry_date: date):
    return STUDY_DAYS.get(entry_date.weekday())


def is_valid_entry(entry_date: date):
    if get_week_number(entry_date) == -1:
        return False, "outside_semester"
    if get_day_name(entry_date) is None:
        return False, "friday"
    return True, "ok"


def check_gate_today(student_id: str) -> bool:
    """Check if a student passed the gate today (Firebase version)."""
    today_str = date.today().isoformat()
    try:
        docs = db.collection('gate_attendance')\
                 .where(filter=FieldFilter('student_id', '==', str(student_id)))\
                 .where(filter=FieldFilter('entry_date', '==', today_str))\
                 .where(filter=FieldFilter('status', '==', 'valid'))\
                 .limit(1).stream()
        return len(list(docs)) > 0
    except Exception:
        # If gate_attendance collection doesn't exist yet, allow entry
        return True

"""
==========================================
Mushref System — Dashboard Routes (Firebase)
==========================================
"""

from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from werkzeug.utils import secure_filename
from config import db
import time
import os
import logging
from datetime import date, datetime, timedelta
from collections import defaultdict
from google.cloud.firestore_v1 import FieldFilter

logger = logging.getLogger(__name__)
dashboard_bp = Blueprint("dashboard", __name__)


def _get_current_academic_week():
    try:
        from config import Config
        semester_start = getattr(Config, "SEMESTER_START_DATE", None)
        if semester_start:
            if isinstance(semester_start, str):
                semester_start = datetime.strptime(semester_start, "%Y-%m-%d").date()
            delta = (date.today() - semester_start).days
            return max(1, min(14, delta // 7 + 1))
    except Exception:
        pass
    iso_week = date.today().isocalendar()[1]
    return max(1, min(14, iso_week % 14 or 14))


def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]


def _get_user_doc(user_id, claims):
    """Get user document from correct collection based on role."""
    role = claims.get("role", "student")
    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
        if doc.exists:
            return doc
    else:
        doc = db.collection('students').document(str(user_id)).get()
        if doc.exists:
            return doc
    return None


# ==============================
# GET /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    role = claims.get("role", "student")

    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
    else:
        doc = db.collection('students').document(str(user_id)).get()

    if not doc or not doc.exists:
        return jsonify({"msg": "مش لاقيه"}), 404

    user = doc.to_dict()
    user["name"] = user.pop("full_name", "") or ""
    user["id"] = doc.id

    if role in ("doctor", "admin"):
        subs = _get_all_docs('subjects', [('doctor_id', '==', user_id)])
        user["subjects"] = [
            {"name": s["subject_name"],
             "display": f"{s['subject_name']} — {s.get('level','')}" if s.get("level") else s["subject_name"]}
            for s in subs
        ]
    else:
        user["subjects"] = []

    return jsonify(user)


# ==============================
# PUT /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["PUT"])
@jwt_required()
def update_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    role = claims.get("role", "student")
    col = 'doctors' if role in ("doctor", "admin") else 'students'
    db.collection(col).document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/stats
# ==============================
@dashboard_bp.route("/stats", methods=["GET"])
@jwt_required()
def get_stats():
    try:
        current_user_id = get_jwt_identity()
        today_str = date.today().isoformat()

        total_students = len(_get_all_docs('students'))

        today_sessions = _get_all_docs('sessions', [
            ('doctor_id', '==', current_user_id),
            ('status', '==', 'active')
        ])
        session_ids_today = [s['_id'] for s in today_sessions if s.get('start_time', '').startswith(today_str)]

        present_set = set()
        for sid in session_ids_today:
            recs = _get_all_docs('attendance_records', [('session_id', '==', sid)])
            for r in recs:
                present_set.add(r.get('student_id'))

        present = len(present_set)
        absent = max(0, total_students - present)
        sessions_today = len(session_ids_today)

        return jsonify({
            "total_students": total_students,
            "present_today": present,
            "absent_today": absent,
            "sessions_today": sessions_today
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ==============================
# GET /dashboard/doctor/stats
# ==============================
@dashboard_bp.route("/doctor/stats", methods=["GET"])
@jwt_required()
def get_doctor_stats():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_att = _get_all_docs('attendance', filters)

    student_records = defaultdict(list)
    for r in all_att:
        student_records[r['student_id']].append(r)

    student_rates = []
    at_risk_set = set()
    for student_id, records in student_records.items():
        effective = sum(1 for r in records if r.get('status') in ('present', 'absent'))
        present = sum(1 for r in records if r.get('status') == 'present')
        if effective > 0:
            student_rates.append((present / effective) * 100)
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                if streak >= 3:
                    at_risk_set.add(student_id)
                    break
            elif rec.get('status') != 'cancelled':
                streak = 0

    total_students = len(student_rates)
    at_risk_students = len(at_risk_set)

    enrolled_students = None
    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs:
            level = sub_docs[0].get('level')
            if level:
                enrolled_students = len(_get_all_docs('students', [('level', '==', level)]))

    # ✅ الإصلاح: استخدم الأسبوع الدراسي الحالي بدل ISO Mon-Fri
    current_week = _get_current_academic_week()
    all_sessions = _get_all_docs('sessions', [('doctor_id', '==', current_user_id)] + (
        [('subject_name', '==', subject_filter)] if subject_filter else []
    ))
    
    # جيب sessions الأسبوع الحالي فقط
    current_week_sessions = [s for s in all_sessions if s.get('week_number') == current_week]
    
    weekly_set = set()
    for s in current_week_sessions:
        recs = _get_all_docs('attendance_records', [('session_id', '==', s['_id'])])
        for r in recs:
            if r.get('status') in ('present', 'late'):
                weekly_set.add(r.get('student_id'))

    return jsonify({
        "total_students": total_students,
        "at_risk_students": at_risk_students,
        "enrolled_students": enrolled_students,
        "weekly_present": len(weekly_set),
        "current_week": current_week,
    })


# ==============================
# GET /dashboard/doctor/at-risk-list
# ==============================
@dashboard_bp.route("/doctor/at-risk-list", methods=["GET"])
@jwt_required()
def get_at_risk_list():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_records = _get_all_docs('attendance', filters)

    students_map = {s['_id']: s for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_records:
        if r.get('status') in ('present', 'absent'):
            grouped[(r['student_id'], r['subject_name'])].append(r)

    at_risk_list = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = max_streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        if max_streak >= 3:
            student = students_map.get(str(student_id), {})
            at_risk_list.append({
                "student_id": student_id,
                "name": student.get("full_name", ""),
                "level": student.get("level", ""),
                "streak": max_streak,
                "subject": subject_name
            })

    at_risk_list.sort(key=lambda x: x["streak"], reverse=True)
    return jsonify({"success": True, "data": at_risk_list})


# ==============================
# GET /dashboard/weekly
# ==============================
@dashboard_bp.route("/weekly", methods=["GET"])
@jwt_required()
def get_weekly():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    # ✅ جيب عدد الطلاب المسجلين
    enrolled_students = 0
    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs and sub_docs[0].get('level'):
            enrolled_students = len(_get_all_docs('students', [('level', '==', sub_docs[0]['level'])]))
    if not enrolled_students:
        enrolled_students = len(_get_all_docs('students'))

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))
    all_sessions = _get_all_docs('sessions', sessions_filters)

    week_map = {i: {"present": 0, "absent": 0, "admin": 0} for i in range(1, 15)}
    weeks_with_sessions = set()

    for session in all_sessions:
        week = session.get('week_number')
        if not week or not (1 <= week <= 14):
            continue
        weeks_with_sessions.add(week)

        recs = _get_all_docs('attendance_records', [('session_id', '==', session['_id'])])
        seen = set()
        for r in recs:
            sid = r.get('student_id')
            if sid in seen:
                continue
            seen.add(sid)
            status = r.get('status', '')
            if status in ('present', 'late'):
                week_map[week]['present'] += 1
            elif status == 'حضور_اداري':
                # ✅ الإصلاح 3: اعتبر الإداري غياب في الرسم البياني
                week_map[week]['absent'] += 1
            else:
                week_map[week]['absent'] += 1

        # ✅ الإصلاح 2: الطلاب اللي معندهمش record = غايبين
        recorded = week_map[week]['present'] + week_map[week]['absent']
        if enrolled_students > recorded:
            week_map[week]['absent'] += (enrolled_students - recorded)

    # ✅ الأسابيع اللي فاتت وما فيهاش session = كل الطلاب غايبين
    current_week = _get_current_academic_week()
    for w in range(1, current_week):
        if w not in weeks_with_sessions:
            week_map[w]['absent'] = enrolled_students

    labels, present_data, absent_data, admin_data = [], [], [], []
    for i in range(1, 15):
        labels.append(f"الأسبوع {i}")
        present_data.append(week_map[i]['present'])
        absent_data.append(week_map[i]['absent'])
        admin_data.append(week_map[i]['admin'])

    return jsonify({
        "labels": labels,
        "present": present_data,
        "absent": absent_data,
        "admin": admin_data
    })
# ==============================
# GET /dashboard/absent-today
# ==============================
@dashboard_bp.route("/absent-today", methods=["GET"])
@jwt_required()
def get_absent_today():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()
    subject_filter = request.args.get("subject", "").strip()

    session_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        session_filters.append(('subject_name', '==', subject_filter))

    today_sessions = [
        s for s in _get_all_docs('sessions', session_filters)
        if s.get('start_time', '')[:10] == today_str
    ]

    present_ids = set()
    for s in today_sessions:
        for r in _get_all_docs('attendance_records', [('session_id', '==', s['_id'])]):
            present_ids.add(r.get('student_id'))

    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs and sub_docs[0].get('level'):
            all_students = _get_all_docs('students', [('level', '==', sub_docs[0]['level'])])
        else:
            all_students = _get_all_docs('students')
    else:
        all_students = _get_all_docs('students')

    absent_list = [
        {"id": s['_id'], "name": s.get('full_name', ''), "email": s.get('email', ''), "total_absences": 0}
        for s in all_students
        if s['_id'] not in present_ids
    ][:20]

    sessions_sorted = sorted(
        _get_all_docs('sessions', [('doctor_id', '==', current_user_id)]),
        key=lambda x: x.get('start_time', ''), reverse=True
    )
    recent_subject = sessions_sorted[0].get('subject_name', '') if sessions_sorted else ''
    subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]

    return jsonify({"students": absent_list, "recent_subject": recent_subject, "subjects": subjects})

# ==============================
# GET /dashboard/live-attendance
# ==============================
@dashboard_bp.route("/live-attendance", methods=["GET"])
@jwt_required()
def get_live_attendance():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    monday = date.today() - timedelta(days=date.today().weekday())
    friday = monday + timedelta(days=4)
    monday_str = monday.isoformat()
    friday_str = friday.isoformat()

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))

    sessions = [
        s for s in _get_all_docs('sessions', sessions_filters)
        if monday_str <= s.get('start_time', '')[:10] <= friday_str
    ]

    records = []
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    for session in sessions:
        att_recs = _get_all_docs('attendance_records', [('session_id', '==', session['_id'])])
        for r in att_recs:
            if r.get('status') in ('present', 'late'):
                student = students_map.get(str(r.get('student_id')), {})
                scanned = r.get('scanned_at', '')
                time_str = scanned[11:16] if len(scanned) >= 16 else ''
                records.append({
                    "student_name": student.get('full_name', ''),
                    "photo_url": None,
                    "subject": session.get('subject_name', ''),
                    "time": time_str,
                    "status": "present"
                })

    records.sort(key=lambda x: x['time'], reverse=True)
    return jsonify(records[:100])


# ==============================
# GET /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["GET"])
@jwt_required()
def get_students():
    current_user_id = get_jwt_identity()
    search = request.args.get("search", "").lower()

    all_students = _get_all_docs('students')
    if search:
        all_students = [s for s in all_students
                        if search in s.get('full_name', '').lower()
                        or search in s.get('email', '').lower()]

    total_sessions = len(_get_all_docs('sessions', [('doctor_id', '==', current_user_id)]))

    # Fix: Fetch all attendance records once and aggregate in memory to avoid N+1 queries
    all_attendance_records = _get_all_docs('attendance_records')
    student_attendance_counts = defaultdict(int)
    for rec in all_attendance_records:
        if rec.get('status') in ('present', 'late'):
            student_attendance_counts[rec.get('student_id')] += 1

    result = []
    for st in all_students:
        attended = student_attendance_counts.get(st['_id'], 0)
        absences = max(0, total_sessions - attended)
        pct = round(attended / total_sessions * 100, 1) if total_sessions > 0 else 0
        result.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "email": st.get('email', ''),
            "nfc_uid": st.get('student_uid') or st.get('card_id') or st.get('nfc_card_id'),
            "photo_url": None,
            "total_sessions": total_sessions,
            "attended_count": attended,
            "absences": absences,
            "attendance_pct": pct,
            "at_risk": pct < 75 if total_sessions > 0 else False
        })

    result.sort(key=lambda x: x['name'])
    return jsonify(result)


# ==============================
# GET /dashboard/students/summary
# ==============================
@dashboard_bp.route("/students/summary", methods=["GET"])
@jwt_required()
def get_students_summary():
    total = len(_get_all_docs('students'))
    total_sessions = len(_get_all_docs('sessions'))
    total_records = len(_get_all_docs('attendance_records'))

    cutoff = (datetime.utcnow() - timedelta(days=7)).isoformat()
    active_docs = db.collection('attendance_records')\
                    .where(filter=FieldFilter('scanned_at', '>=', cutoff))\
                    .stream()
    active_students = len(set(doc.to_dict().get('student_id') for doc in active_docs))

    max_possible = total_sessions * total if total_sessions > 0 and total > 0 else 1
    attendance_pct = round(total_records / max_possible * 100, 1)

    at_risk = 0
    if total_sessions > 0:
        all_att_records = _get_all_docs('attendance_records')
        att_by_student = {}
        for r in all_att_records:
            sid = r.get('student_id')
            att_by_student[sid] = att_by_student.get(sid, 0) + 1
        for st in _get_all_docs('students'):
            attended = att_by_student.get(st['_id'], 0)
            if attended < total_sessions * 0.75:
                at_risk += 1

    return jsonify({
        "total": total,
        "active": active_students,
        "attendance_pct": attendance_pct,
        "at_risk": at_risk
    })


# ==============================
# POST /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["POST"])
@jwt_required()
def add_student():
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "123")
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    existing = list(db.collection('students').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if existing:
        return jsonify({"success": False, "message": "البريد مسجّل مسبقاً"}), 409

    from werkzeug.security import generate_password_hash
    new_doc = db.collection('students').add({
        "full_name": name,
        "email": email,
        "password_hash": generate_password_hash(password),
        "student_uid": nfc_uid,
        "card_id": nfc_uid,
        "nfc_card_id": nfc_uid
    })
    return jsonify({"success": True, "id": new_doc[1].id, "message": "تم إضافة الطالب بنجاح"})


# ==============================
# PUT /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["PUT"])
@jwt_required()
def edit_student(sid):
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    try:
        db.collection('students').document(str(sid)).update({
            "full_name": name,
            "email": email,
            "student_uid": nfc_uid,
            "card_id": nfc_uid,
            "nfc_card_id": nfc_uid
        })
    except Exception as e:
        logger.error(f"[EDIT STUDENT ERROR] {e}")
        return jsonify({"success": False, "message": "حدث خطأ أثناء التحديث"}), 500
    return jsonify({"success": True, "message": "تم تحديث بيانات الطالب"})


# ==============================
# DELETE /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["DELETE"])
@jwt_required()
def delete_student_api(sid):
    recs = db.collection('attendance_records')\
             .where(filter=FieldFilter('student_id', '==', str(sid))).stream()
    for r in recs:
        r.reference.delete()

    doc_ref = db.collection('students').document(str(sid))
    if not doc_ref.get().exists:
        return jsonify({"success": False, "message": "الطالب غير موجود"}), 404

    doc_ref.delete()
    return jsonify({"success": True, "message": "تم حذف الطالب"})


# ==============================
# GET /dashboard/student/me
# ==============================
@dashboard_bp.route("/student/me", methods=["GET"])
@jwt_required()
def get_my_data():
    user_id = get_jwt_identity()
    claims = get_jwt()
    account_type = claims.get("account_type", "student")

    if account_type == "student":
        doc = db.collection('students').document(str(user_id)).get()
    else:
        doc = db.collection('doctors').document(str(user_id)).get()

    if not doc.exists:
        return jsonify({"success": False, "message": "مش لاقيه"}), 404

    user = doc.to_dict()
    user_data = {
        "id": doc.id,
        "name": user.get("full_name", ""),
        "email": user.get("email", ""),
        "nfc_uid": user.get("student_uid") or user.get("card_id") or user.get("nfc_card_id"),
        "photo_url": None
    }

    all_sessions = _get_all_docs('sessions')
    total = len(all_sessions)
    present_recs = _get_all_docs('attendance_records', [
        ('student_id', '==', user_id),
        ('status', 'in', ['present', 'late'])
    ])
    attended = len(present_recs)

    subjects_list = []
    subjects_docs = _get_all_docs('subjects')
    for sub in subjects_docs:
        sub_sessions = [s for s in all_sessions if s.get('subject_name') == sub['subject_name']]
        sub_total = len(sub_sessions)
        sub_ids = [s['_id'] for s in sub_sessions]
        sub_attended = sum(
            1 for r in _get_all_docs('attendance_records', [('student_id', '==', user_id)])
            if r.get('session_id') in sub_ids and r.get('status') in ('present', 'late')
        )
        subjects_list.append({
            "subject": sub['subject_name'],
            "total": sub_total,
            "attended": sub_attended
        })

    log_recs = sorted(
        _get_all_docs('attendance_records', [('student_id', '==', user_id)]),
        key=lambda r: r.get('scanned_at', ''), reverse=True
    )[:20]

    sessions_map = {s['_id']: s for s in all_sessions}
    log = []
    for r in log_recs:
        session = sessions_map.get(r.get('session_id'), {})
        log.append({
            "date": r.get('scanned_at', '')[:10],
            "subject": session.get('subject_name', ''),
            "status": r.get('status', '')
        })

    return jsonify({
        "user": user_data,
        "stats": {
            "total_sessions": total,
            "attended": attended,
            "attendance_rate": round(attended / total * 100, 1) if total > 0 else 0
        },
        "subjects": subjects_list,
        "log": log
    })


# ==============================
# POST /dashboard/student/me/photo
# ==============================
@dashboard_bp.route("/student/me/photo", methods=["POST"])
@jwt_required()
def upload_student_photo():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الإجراء مخصص للطلاب فقط"}), 403

    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"student_{user_id}_{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    db.collection('students').document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/schedule
# ==============================
@dashboard_bp.route("/schedule", methods=["GET"])
@jwt_required()
def get_schedule():
    try:
        schedule_docs = _get_all_docs('schedule')
    except Exception:
        return jsonify({})

    if not schedule_docs:
        return jsonify({})

    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    total_students = len(_get_all_docs('students'))

    day_ar = {
        'saturday': 'السبت', 'sunday': 'الأحد', 'monday': 'الإثنين',
        'tuesday': 'الثلاثاء', 'wednesday': 'الأربعاء',
        'thursday': 'الخميس', 'friday': 'الجمعة'
    }
    day_order = ['saturday', 'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday']

    result = {}
    for r in sorted(schedule_docs, key=lambda x: (
        day_order.index(x.get('day_of_week', 'saturday')) if x.get('day_of_week') in day_order else 99,
        x.get('slot_number', 1)
    )):
        day_key = r.get("day_of_week", "")
        day_name = day_ar.get(day_key, day_key)
        if day_name not in result:
            result[day_name] = []

        doctor_id = r.get("doctor_id")
        doctor = doctors_map.get(str(doctor_id), {}) if doctor_id else {}
        doctor_name = r.get("doctor_name_text") or doctor.get("full_name", "غير محدد")

        att_recs = _get_all_docs('attendance_records')
        subject_sessions = [s for s in _get_all_docs('sessions') if s.get('subject_name') == r.get('subject')]
        sub_session_ids = {s['_id'] for s in subject_sessions}
        attended = len(set(a.get('student_id') for a in att_recs if a.get('session_id') in sub_session_ids))
        rate = round(attended / (total_students or 1) * 100, 1)

        def fmt_time(t):
            if not t:
                return ""
            if isinstance(t, str):
                return t[:5]
            return str(t)

        result[day_name].append({
            "id": r.get("_id"),
            "subject": r.get("subject"),
            "group": r.get("group_name"),
            "doctor": doctor_name,
            "slot": r.get("slot_number", 1),
            "start": fmt_time(r.get("start_time")),
            "end": fmt_time(r.get("end_time")),
            "hall": r.get("hall", ""),
            "attendance_rate": rate
        })

    return jsonify(result)


# ==============================
# GET /dashboard/student/schedule
# ==============================
@dashboard_bp.route("/student/schedule", methods=["GET"])
@jwt_required()
def get_student_schedule():
    return get_schedule()

@dashboard_bp.route("/student/attendance", methods=["GET"])
@jwt_required()
def get_student_attendance():
    student_id = get_jwt_identity()
    subject = request.args.get("subject")
    if not subject:
        return jsonify({"success": False, "message": "subject مطلوب"}), 400

    sessions = _get_all_docs('sessions', [('subject_name', '==', subject)])
    att_recs = _get_all_docs('attendance_records', [('student_id', '==', str(student_id))])
    att_map = {str(r.get('session_id')): r for r in att_recs}
    records = {}
    for s in sessions:
        w = s.get('week_number')
        if not w:
            continue
        sid = str(s['_id'])

        if records.get(w, {}).get('status') == 'present':
            continue

        if s.get('status') == 'cancelled':
            if w not in records:
                records[w] = {"status": "cancelled"}
        elif sid in att_map and att_map[sid].get('status') == 'present':
            records[w] = {"status": "present"}
        elif sid in att_map and att_map[sid].get('status') == 'حضور_اداري':
            if w not in records:
                records[w] = {"status": "حضور_اداري"}
        else:
            if w not in records:
                records[w] = {"status": "absent"}

    return jsonify({"success": True, "records": records})
# ==============================
# GET /dashboard/reports
# ==============================
@dashboard_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports():
    date_from = request.args.get("from", "")
    date_to = request.args.get("to", "")
    subject = request.args.get("subject", "")
    current_user_id = get_jwt_identity()

    all_sessions = _get_all_docs('sessions')
    if date_from:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] >= date_from]
    if date_to:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] <= date_to]
    if subject:
        all_sessions = [s for s in all_sessions if s.get('subject_name') == subject]
    total_sessions = len(all_sessions)
    session_ids = {s['_id'] for s in all_sessions}

    all_students = _get_all_docs('students')
    total_students = len(all_students)

    all_att = _get_all_docs('attendance_records')
    filtered_att = [r for r in all_att if r.get('session_id') in session_ids]
    if date_from:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] >= date_from]
    if date_to:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] <= date_to]
    total_present = len(filtered_att)

    att_by_student = {}
    for r in filtered_att:
        sid = r.get('student_id')
        att_by_student[sid] = att_by_student.get(sid, 0) + 1

    students_result = []
    for st in all_students:
        attended = att_by_student.get(st['_id'], 0)
        students_result.append({
            "name": st.get('full_name', ''),
            "attended": attended,
            "total_sessions": total_sessions,
            "rate": round(attended / (total_sessions or 1) * 100, 1),
            "absent": max(0, total_sessions - attended)
        })
    students_result.sort(key=lambda x: x['attended'], reverse=True)

    subjects_list = list(set(
        s.get('subject_name') for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('subject_name')
    ))

    max_possible = total_sessions * total_students
    present_pct = round(total_present / (max_possible or 1) * 100, 1)
    absent_pct = round((max_possible - total_present) / (max_possible or 1) * 100, 1)

    return jsonify({
        "summary": {
            "total_sessions": total_sessions,
            "total_students": total_students,
            "present_pct": present_pct,
            "absent_pct": absent_pct
        },
        "students": students_result[:50],
        "subjects": subjects_list
    })


# ==============================
# GET /dashboard/current-session
# ==============================
@dashboard_bp.route("/current-session", methods=["GET"])
@jwt_required()
def get_current_session():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    sessions = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    today_sessions = [s for s in sessions if s.get('start_time', '')[:10] == today_str]

    if not today_sessions:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    active = None
    for s in sorted(today_sessions, key=lambda x: x.get('start_time', ''), reverse=True):
        start_str = s.get('start_time', '')
        try:
            start_dt = datetime.fromisoformat(start_str)
            if datetime.utcnow() - start_dt > timedelta(hours=8):
                db.collection('sessions').document(s['_id']).update({
                    'status': 'completed',
                    'end_time': datetime.utcnow().isoformat()
                })
                continue
        except Exception:
            pass
        active = s
        break

    if not active:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    return jsonify({
        "session_id": active['_id'],
        "subject": active.get('subject_name'),
        "started_at": active.get('start_time'),
        "week_number": active.get('week_number'),
        "doctor_id": active.get('doctor_id')
    })


# ==============================
# POST /dashboard/sessions/start
# ==============================
@dashboard_bp.route("/sessions/start", methods=["POST"])
@jwt_required()
def start_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json() or {}
    subject = data.get("subject", "").strip()

    if not subject:
        return jsonify({"success": False, "message": "يجب تحديد المادة"}), 400

    week_number = max(1, min(14, int(data.get("week_number") or _get_current_academic_week())))
    today_str = date.today().isoformat()

    existing = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    existing_today = [s for s in existing if s.get('start_time', '')[:10] == today_str]
    if existing_today:
        return jsonify({
            "success": True,
            "session_id": existing_today[0]['_id'],
            "message": "يوجد جلسة مفتوحة بالفعل"
        })

    new_doc = db.collection('sessions').add({
        "doctor_id": current_user_id,
        "subject_name": subject,
        "week_number": week_number,
        "status": "active",
        "start_time": datetime.utcnow().isoformat()
    })
    new_id = new_doc[1].id
    return jsonify({"success": True, "session_id": new_id, "message": "تم بدء الجلسة بنجاح"})


# ==============================
# POST /dashboard/sessions/admin-attendance
# ==============================
@dashboard_bp.route("/sessions/admin-attendance", methods=["POST"])
@jwt_required()
def admin_attendance():
    from firebase_admin import firestore
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "غير مصرح"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json() or {}
    session_id = data.get("session_id")
    reason = data.get("reason", "").strip()

    if not session_id:
        return jsonify({"success": False, "message": "معرف الجلسة مطلوب"}), 400
    if not reason:
        return jsonify({"success": False, "message": "السبب مطلوب"}), 400

    session_ref = db.collection('sessions').document(session_id)
    session_doc = session_ref.get()
    if not session_doc.exists:
        return jsonify({"success": False, "message": "الجلسة غير موجودة"}), 404
        
    session_data = session_doc.to_dict()
    if session_data.get('doctor_id') != current_user_id:
        return jsonify({"success": False, "message": "هذه الجلسة لا تخصك"}), 403

    subject_name = session_data.get('subject_name')
    week_number = session_data.get('week_number')

    existing_admin = _get_all_docs('attendance_records', [
        ('session_id', '==', session_id),
        ('status', '==', 'حضور_اداري')
    ])
    if len(existing_admin) > 0:
        return jsonify({"success": False, "message": "تم تسجيل حضور إداري لهذه الجلسة مسبقاً"}), 400

    existing_records = _get_all_docs('attendance_records', [('session_id', '==', session_id)])
    existing_student_ids = {r.get('student_id') for r in existing_records}

    sub_docs = _get_all_docs('subjects', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name)
    ])
    
    if sub_docs and sub_docs[0].get('level'):
        level = sub_docs[0].get('level')
        all_students = _get_all_docs('students', [('level', '==', level)])
    else:
        all_students = _get_all_docs('students')

    batch = db.batch()
    records_added = 0
    batch_count = 0
    now_str = datetime.utcnow().isoformat()

    for st in all_students:
        student_id = st['_id']
        if student_id not in existing_student_ids:
            new_ref = db.collection('attendance_records').document()
            batch.set(new_ref, {
                "student_id": student_id,
                "student_name": st.get('full_name', st.get('name', '')),
                "session_id": session_id,
                "subject_id": subject_name,
                "subject_name": subject_name,
                "week_number": week_number,
                "doctor_id": current_user_id,
                "status": "حضور_اداري",
                "excuse": True,
                "reason": reason,
                "marked_by": "admin",
                "timestamp": firestore.SERVER_TIMESTAMP,
                "date": now_str[:10],
                "time": now_str[11:16],
                "affects_absence": False
            })
            records_added += 1
            batch_count += 1
            
            # Commit batch every 450 documents to avoid Firestore's 500 limit
            if batch_count >= 450:
                batch.commit()
                batch = db.batch()
                batch_count = 0

    if batch_count > 0:
        batch.commit()

    return jsonify({
        "success": True, 
        "message": f"تم تسجيل الحضور الإداري لـ {records_added} طلاب بنجاح"
    })


# ==============================
# POST /dashboard/sessions/end
# ==============================
@dashboard_bp.route("/sessions/end", methods=["POST"])
@jwt_required()
def end_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    active = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id), ('status', '==', 'active')])
        if s.get('start_time', '')[:10] == today_str
    ]
    if not active:
        return jsonify({"success": False, "message": "لا توجد جلسة مفتوحة لإنهائها"}), 404

    session = sorted(active, key=lambda x: x.get('start_time', ''), reverse=True)[0]
    db.collection('sessions').document(session['_id']).update({
        'status': 'completed',
        'end_time': datetime.utcnow().isoformat()
    })
    return jsonify({"success": True, "message": "تم إنهاء الجلسة", "subject": session.get('subject_name', ''), "warnings": []})


# ==============================
# Grade Components & Grades
# ==============================
@dashboard_bp.route("/grade-components", methods=["GET"])
@jwt_required()
def get_grade_components():
    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "").strip()
    filters = [('doctor_id', '==', current_user_id)]
    if subject:
        filters.append(('subject_name', '==', subject))
    components = _get_all_docs('grade_components', filters)
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))
    return jsonify({"success": True, "components": components})


@dashboard_bp.route("/grade-components", methods=["POST"])
@jwt_required()
def add_grade_component():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject = data.get("subject_name", "").strip()
    name = data.get("component_name", "").strip()
    max_score = data.get("max_score", 0)
    if not subject or not name or not max_score:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    new_doc = db.collection('grade_components').add({
        "subject_name": subject,
        "doctor_id": current_user_id,
        "component_name": name,
        "max_score": max_score
    })
    return jsonify({"success": True, "message": "تم إضافة المكون بنجاح", "id": new_doc[1].id})


@dashboard_bp.route("/grade-components/<comp_id>", methods=["DELETE"])
@jwt_required()
def delete_grade_component(comp_id):
    db.collection('grade_components').document(str(comp_id)).delete()
    return jsonify({"success": True})


@dashboard_bp.route("/grades", methods=["GET"])
@jwt_required()
def get_grades():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "current_subject": "", "components": []})

    target_subject = subject if subject and subject in doctor_subjects else doctor_subjects[0]

    components = _get_all_docs('grade_components', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))

    all_students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    grades_data = _get_all_docs('student_grades')

    student_map = {s['_id']: {**s, "name": s.get('full_name', ''), "id": s['_id'], "grades": {}, "total": 0} for s in all_students}
    comp_ids = {c['_id'] for c in components}

    for g in grades_data:
        if g.get('component_id') in comp_ids:
            sid = g.get('student_id')
            if sid in student_map:
                student_map[sid]['grades'][str(g['component_id'])] = float(g.get('score', 0))
                student_map[sid]['total'] += float(g.get('score', 0))

    return jsonify({
        "students": list(student_map.values()),
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "components": components
    })


@dashboard_bp.route("/grades", methods=["POST"])
@jwt_required()
def save_grades_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    grades_list = data.get("grades", [])
    if not grades_list:
        return jsonify({"success": False, "message": "لا يوجد بيانات للحفظ"}), 400

    valid_comp_ids = {c['_id'] for c in _get_all_docs('grade_components', [('doctor_id', '==', current_user_id)])}

    for g in grades_list:
        student_id = g.get("student_id")
        component_id = g.get("component_id")
        score = g.get("score")
        if not student_id or not component_id or score is None:
            continue
        if str(component_id) not in valid_comp_ids:
            continue
        existing = list(
            db.collection('student_grades')
            .where(filter=FieldFilter('student_id', '==', str(student_id)))
            .where(filter=FieldFilter('component_id', '==', str(component_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"score": float(score)})
        else:
            db.collection('student_grades').add({
                "student_id": str(student_id),
                "component_id": str(component_id),
                "score": float(score)
            })

    return jsonify({"success": True, "message": "تم حفظ الدرجات بنجاح"})


@dashboard_bp.route("/student/grades", methods=["GET"])
@jwt_required()
def get_student_grades():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الـ endpoint للطلاب فقط"}), 403

    grades_data = _get_all_docs('student_grades', [('student_id', '==', user_id)])
    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    comp_map = {c['_id']: c for c in _get_all_docs('grade_components')}

    subject_map = {}
    for g in grades_data:
        comp = comp_map.get(g.get('component_id'), {})
        subj = comp.get('subject_name', '')
        if not subj:
            continue
        doctor = doctors_map.get(comp.get('doctor_id', ''), {})
        if subj not in subject_map:
            subject_map[subj] = {
                "subject": subj,
                "doctor_name": doctor.get('full_name', ''),
                "components": [],
                "total": 0,
                "total_max": 0
            }
        score = float(g.get('score', 0))
        max_s = float(comp.get('max_score', 0))
        subject_map[subj]['components'].append({
            "name": comp.get('component_name', ''),
            "score": score,
            "max": max_s
        })
        subject_map[subj]['total'] += score
        subject_map[subj]['total_max'] += max_s

    return jsonify({"grades": list(subject_map.values())})


# ==============================
# Weekly Attendance
# ==============================
def check_consecutive_absence(student_id, subject_name, doctor_id):
    records = _get_all_docs('attendance', [
        ('student_id', '==', str(student_id)),
        ('subject_name', '==', subject_name),
        ('doctor_id', '==', str(doctor_id))
    ])
    status_map = {r['week_number']: r['status'] for r in records}
    max_streak = current_streak = 0
    for week in range(1, 15):
        status = status_map.get(week)
        if status == 'absent':
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        elif status == 'cancelled':
            continue
        else:
            current_streak = 0

    has_warning = max_streak >= 3
    return {
        "has_warning": has_warning,
        "max_streak": max_streak,
        "current_streak": current_streak,
        "details": f"غاب {max_streak} أسابيع متتالية في مادة «{subject_name}»" if has_warning else ""
    }


@dashboard_bp.route("/attendance", methods=["POST"])
@jwt_required()
def save_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    student_id = str(data.get("student_id", ""))
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    status = data.get("status", "absent").strip()
    note = data.get("note", "").strip() or None

    if not student_id or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400
    if status not in ("present", "absent", "cancelled"):
        return jsonify({"success": False, "message": "الحالة غير صالحة"}), 400

    existing = list(
        db.collection('attendance')
        .where(filter=FieldFilter('student_id', '==', student_id))
        .where(filter=FieldFilter('subject_name', '==', subject_name))
        .where(filter=FieldFilter('week_number', '==', week_number))
        .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
        .limit(1).stream()
    )
    if existing:
        existing[0].reference.update({"status": status, "note": note})
    else:
        db.collection('attendance').add({
            "student_id": student_id,
            "doctor_id": str(current_user_id),
            "subject_name": subject_name,
            "week_number": week_number,
            "status": status,
            "note": note
        })

    warning = check_consecutive_absence(student_id, subject_name, current_user_id)
    return jsonify({
        "success": True,
        "message": "تم حفظ الحضور بنجاح",
        "warning": warning if warning["has_warning"] else None
    })


@dashboard_bp.route("/attendance/batch", methods=["POST"])
@jwt_required()
def save_attendance_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    records = data.get("records", [])
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")

    if not records or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    saved = 0
    warnings = []
    for rec in records:
        student_id = str(rec.get("student_id", ""))
        status = rec.get("status", "absent").strip()
        note = rec.get("note", "").strip() or None
        if not student_id or status not in ("present", "absent", "cancelled"):
            continue

        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', student_id))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": status, "note": note})
        else:
            db.collection('attendance').add({
                "student_id": student_id,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": status,
                "note": note
            })
        saved += 1

        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        if warning["has_warning"]:
            s_doc = db.collection('students').document(student_id).get()
            student_name = s_doc.to_dict().get('full_name', f'#{student_id}') if s_doc.exists else f'#{student_id}'
            warnings.append({
                "student_id": student_id,
                "student_name": student_name,
                "max_streak": warning["max_streak"],
                "details": warning["details"]
            })

    return jsonify({
        "success": True,
        "message": f"تم حفظ حضور {saved} طالب",
        "saved_count": saved,
        "warnings": warnings
    })


@dashboard_bp.route("/attendance", methods=["GET"])
@jwt_required()
def get_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "records": {}})

    target_subject = subject_name if subject_name and subject_name in doctor_subjects else doctor_subjects[0]

    students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    raw_records = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])

    records = {}
    for r in raw_records:
        sid = r['student_id']
        if sid not in records:
            records[sid] = {}
        records[sid][r['week_number']] = {"status": r['status'], "note": r.get('note')}

    return jsonify({
        "students": [{"id": s['_id'], "name": s.get('full_name', '')} for s in students],
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "records": records
    })


@dashboard_bp.route("/attendance/cancel-week", methods=["POST"])
@jwt_required()
def cancel_week():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    note = data.get("note", "محاضرة ملغاة").strip()

    if not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    all_students = _get_all_docs('students')
    for student in all_students:
        sid = str(student['_id'])
        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', sid))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": "cancelled", "note": note})
        else:
            db.collection('attendance').add({
                "student_id": sid,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": "cancelled",
                "note": note
            })

    return jsonify({
        "success": True,
        "message": f"تم إلغاء محاضرة الأسبوع {week_number} — {len(all_students)} طالب",
        "cancelled_count": len(all_students)
    })


@dashboard_bp.route("/attendance/check-absence/<student_id>", methods=["GET"])
@jwt_required()
def check_absence_endpoint(student_id):
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    if not subject_name:
        subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
        results = [{"subject": subj, **check_consecutive_absence(student_id, subj, current_user_id)} for subj in subjects]
        return jsonify({
            "student_id": student_id,
            "has_warning": any(r["has_warning"] for r in results),
            "subjects": results
        })
    else:
        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        return jsonify({"student_id": student_id, "subject": subject_name, **warning})


@dashboard_bp.route("/student/weekly-stats", methods=["GET"])
@jwt_required()
def get_student_weekly_stats():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    weekly = {str(w): {"present": 0, "absent": 0, "cancelled": 0} for w in range(1, 15)}
    totals = {"present": 0, "absent": 0, "cancelled": 0}

    for row in rows:
        wk = str(row.get("week_number", ""))
        st = row.get("status", "")
        if wk in weekly and st in totals:
            weekly[wk][st] += 1
            totals[st] += 1

    return jsonify({"weekly": weekly, "totals": totals})


@dashboard_bp.route("/warnings", methods=["GET"])
@jwt_required()
def get_warnings():
    all_att = _get_all_docs('attendance')
    students_map = {s['_id']: s.get('full_name', '') for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_att:
        grouped[(r.get('student_id'), r.get('subject_name'))].append(r)

    warnings = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        consecutive = []
        current_streak = []
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                current_streak.append(rec['week_number'])
            else:
                if len(current_streak) >= 3:
                    consecutive = current_streak[:]
                current_streak = []
        if len(current_streak) >= 3:
            consecutive = current_streak[:]
        if len(consecutive) >= 3:
            warnings.append({
                "student_id": student_id,
                "student_name": students_map.get(str(student_id), ''),
                "subject": subject_name,
                "consecutive_absences": len(consecutive),
                "weeks": consecutive
            })

    return jsonify({"success": True, "warnings": warnings})


@dashboard_bp.route("/student/warnings", methods=["GET"])
@jwt_required()
def get_student_warnings():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    by_subject = defaultdict(list)
    for r in rows:
        by_subject[r.get('subject_name', '')].append(r)

    warnings = []
    for subject_name, records in by_subject.items():
        total = sum(1 for r in records if r.get('status') != 'cancelled')
        attended = sum(1 for r in records if r.get('status') in ('present', 'late'))
        absent = sum(1 for r in records if r.get('status') == 'absent')
        if total <= 0:
            continue
        pct = round(attended / total * 100, 1)
        if pct < 75:
            warnings.append({
                "subject": subject_name,
                "current_percentage": pct,
                "attendance_percentage": pct,
                "consecutive_absences": absent,
                "weeks": []
            })

    return jsonify({"success": True, "warnings": warnings})


# ==============================
# GET /dashboard/ai-insights
# ==============================
@dashboard_bp.route("/ai-insights", methods=["GET"])
@jwt_required()
def get_ai_insights():
    current_user_id = get_jwt_identity()
    all_students = _get_all_docs('students')
    all_sessions = _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
    total_sessions = len(all_sessions)

    # Sort all sessions by week number to track consecutive absences
    occurred_weeks = sorted(list(set([s.get('week_number', 0) for s in all_sessions if s.get('week_number')])))
    
    # For recent_absences, consider the last 3 weeks
    recent_weeks_threshold = occurred_weeks[-3:] if len(occurred_weeks) >= 3 else occurred_weeks

    students_stats = []
    for st in all_students:
        att = _get_all_docs('attendance_records', [('student_id', '==', st['_id'])])
        lates = sum(1 for r in att if r.get('status') == 'late')
        absences = max(0, total_sessions - len(att))
        
        # Determine which weeks the student attended
        attended_weeks = set([r.get('week_number', 0) for r in att if r.get('week_number')])
        
        # Calculate streaks
        current_streak = 0
        max_streak = 0
        recent_absences = 0
        
        for w in occurred_weeks:
            if w not in attended_weeks:
                current_streak += 1
                max_streak = max(max_streak, current_streak)
                if w in recent_weeks_threshold:
                    recent_absences += 1
            else:
                current_streak = 0
                
        students_stats.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "total_sessions": total_sessions,
            "lates": lates,
            "absences": absences,
            "max_streak": max_streak,
            "recent_absences": recent_absences
        })

    try:
        from models.ai_engine import generate_insights
        insights = generate_insights(students_stats)
    except Exception:
        insights = []

    return jsonify(insights)

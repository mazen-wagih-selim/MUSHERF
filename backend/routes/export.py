from flask import Blueprint, jsonify, request, send_file
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from config import db
from google.cloud.firestore_v1 import FieldFilter
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from docx import Document
from datetime import date
import io

export_bp = Blueprint("export", __name__)

# ── Shared Styles ──────────────────────────────────────────────────
_header_font = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
_header_fill = PatternFill(start_color='0099CC', end_color='0099CC', fill_type='solid')
_header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
_cell_font = Font(name='Cairo', size=11)
_cell_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
_thin_border = Border(
    left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
    top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
)
_present_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
_absent_fill  = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
_cancelled_fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
_title_font = Font(name='Cairo', bold=True, size=14, color='1A3C5E')
_subtitle_font = Font(name='Cairo', bold=True, size=11, color='555555')
_status_display = {'present': 'Present', 'absent': 'Absent', 'cancelled': 'Cancelled'}


def _apply_cell_style(cell, font=None, align=None, fill=None, border=None):
    if font:   cell.font = font
    if align:  cell.alignment = align
    if fill:   cell.fill = fill
    if border: cell.border = border


def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]


# ==============================
# GET /export/attendance/<session_id>
# ==============================
@export_bp.route("/attendance/<session_id>", methods=["GET"])
@jwt_required()
def export_attendance(session_id):
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    # Get session info
    session_doc = db.collection('sessions').document(str(session_id)).get()
    session_info = session_doc.to_dict() if session_doc.exists else {}

    # Get attendance records with student info
    att_recs = _get_all_docs('attendance_records', [('session_id', '==', str(session_id))])
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    records = []
    for r in sorted(att_recs, key=lambda x: x.get('scanned_at', '')):
        student = students_map.get(str(r.get('student_id')), {})
        records.append({
            "name": student.get('full_name', ''),
            "student_level": student.get('level', ''),
            "subject": session_info.get('subject_name', ''),
            "week_number": session_info.get('week_number', 1),
            "scanned_at": r.get('scanned_at', ''),
            "status": r.get('status', 'present')
        })

    # Build Excel
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "حضور"
    ws.sheet_view.rightToLeft = True

    header_font = Font(name='Cairo', bold=True, size=13, color='FFFFFF')
    header_fill = PatternFill(start_color='1A1A2E', end_color='1A1A2E', fill_type='solid')
    header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    thin_border = Border(
        left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
    )
    normal_font = Font(name='Cairo', size=12)
    normal_align = Alignment(horizontal='center', vertical='center')
    name_font = Font(name='Cairo', bold=True, size=14, color='006100')
    name_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    week_font = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
    week_fill = PatternFill(start_color='0070C0', end_color='0070C0', fill_type='solid')
    present_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    present_font = Font(name='Cairo', bold=True, size=12, color='006100')
    absent_fill  = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    absent_font  = Font(name='Cairo', bold=True, size=12, color='9C0006')
    cancelled_fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
    cancelled_font = Font(name='Cairo', bold=True, size=12, color='595959')

    headers = ["رقم", "اسم الطالب", "الفرقة/السنة", "رقم الأسبوع", "اسم المادة", "الحالة", "التاريخ والوقت"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font; cell.fill = header_fill
        cell.alignment = header_align; cell.border = thin_border

    status_display = {'present': 'حاضر', 'late': 'حاضر (متأخر)', 'absent': 'غائب', 'cancelled': 'ملغاة'}

    for i, r in enumerate(records, 2):
        row_num = i - 1
        ws.cell(row=i, column=1, value=row_num).font = normal_font
        ws.cell(row=i, column=1).alignment = normal_align
        ws.cell(row=i, column=1).border = thin_border

        c = ws.cell(row=i, column=2, value=r["name"])
        c.font = name_font; c.fill = name_fill
        c.alignment = Alignment(horizontal='right', vertical='center'); c.border = thin_border

        c = ws.cell(row=i, column=3, value=r.get("student_level") or "—")
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

        c = ws.cell(row=i, column=4, value=r.get("week_number") or 1)
        c.font = week_font; c.fill = week_fill; c.alignment = normal_align; c.border = thin_border

        c = ws.cell(row=i, column=5, value=r.get("subject") or "—")
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

        status = r.get("status") or "present"
        c = ws.cell(row=i, column=6, value=status_display.get(status, status))
        c.alignment = normal_align; c.border = thin_border
        if status in ('present', 'late'):
            c.font = present_font; c.fill = present_fill
        elif status == 'absent':
            c.font = absent_font; c.fill = absent_fill
        elif status == 'cancelled':
            c.font = cancelled_font; c.fill = cancelled_fill
        else:
            c.font = normal_font

        scanned = r.get("scanned_at", "")
        time_str = scanned[:16].replace("T", " ") if scanned else "—"
        c = ws.cell(row=i, column=7, value=time_str)
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

    ws.column_dimensions['A'].width = 8;  ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 18; ws.column_dimensions['D'].width = 14
    ws.column_dimensions['E'].width = 25; ws.column_dimensions['F'].width = 18
    ws.column_dimensions['G'].width = 22

    output = io.BytesIO()
    wb.save(output); output.seek(0)

    subject_name = session_info.get("subject_name", "Attendance")
    safe_subject = "".join(ch if ch.isalnum() or ch in (" ", "_", "-") else "_" for ch in str(subject_name)).strip().replace(" ", "_") or "Attendance"
    filename = f"{safe_subject}_{date.today().isoformat()}.xlsx"

    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/current
# ==============================
@export_bp.route("/current", methods=["GET"])
@jwt_required()
def export_current_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    sessions = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('start_time', '')[:10] == today_str
    ]
    if not sessions:
        return jsonify({"success": False, "message": "لا توجد جلسة مفتوحة اليوم"}), 404

    latest = sorted(sessions, key=lambda x: x.get('start_time', ''), reverse=True)[0]
    return export_attendance(latest['_id'])


# ==============================
# GET /export/at-risk-word
# ==============================
@export_bp.route("/at-risk-word", methods=["GET"])
@jwt_required()
def export_at_risk_word():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))

    all_records = [r for r in _get_all_docs('attendance', filters) if r.get('status') in ('present', 'absent')]
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    from collections import defaultdict
    from itertools import groupby

    grouped = defaultdict(list)
    for r in all_records:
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
                "name": student.get('full_name', 'Unknown'),
                "level": student.get('level', 'Unknown'),
                "streak": max_streak,
                "subject": subject_name
            })

    at_risk_list.sort(key=lambda x: x["streak"], reverse=True)

    doc = Document()
    doc.add_heading('قائمة الطلاب في خطر', 0)
    p = doc.add_paragraph()
    p.add_run(f'تاريخ التقرير: {date.today().isoformat()}').bold = True
    if subject_filter:
        p2 = doc.add_paragraph()
        p2.add_run(f'المادة: {subject_filter}').bold = True

    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    hdr[0].text = 'مرات الغياب المتتالية'
    hdr[1].text = 'الفرقة/السنة'
    hdr[2].text = 'اسم المادة'
    hdr[3].text = 'اسم الطالب'

    for item in at_risk_list:
        row_cells = table.add_row().cells
        row_cells[0].text = str(item['streak'])
        row_cells[1].text = str(item['level'])
        row_cells[2].text = str(item['subject'])
        row_cells[3].text = str(item['name'])

    output = io.BytesIO()
    doc.save(output); output.seek(0)
    filename = f"At_Risk_Students_{date.today().isoformat()}.docx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/weekly-attendance
# ==============================
@export_bp.route("/weekly-attendance", methods=["GET"])
@jwt_required()
def export_weekly_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "").strip()
    week_number = request.args.get("week", type=int)

    if not subject_name or not week_number:
        return jsonify({"success": False, "message": "يجب تحديد المادة ورقم الأسبوع"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    all_students = sorted(_get_all_docs('students'), key=lambda s: s.get('full_name', ''))
    week_att = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name),
        ('week_number', '==', week_number)
    ])
    att_by_student = {r['student_id']: r for r in week_att}

    is_cancelled_week = bool(week_att) and all(r.get('status') == 'cancelled' for r in week_att)
    cancel_note = next((r.get('note', '') for r in week_att if r.get('note')), '') if is_cancelled_week else ''

    records = []
    for st in all_students:
        att = att_by_student.get(str(st['_id']), {})
        records.append({
            "name": st.get('full_name', ''),
            "status": att.get('status'),
            "note": att.get('note', '')
        })

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = f"Week {week_number}"
    ws.sheet_view.rightToLeft = True
    row = 1

    title_cell = ws.cell(row=row, column=1, value=f"{subject_name} — Week {week_number}")
    _apply_cell_style(title_cell, font=_title_font, align=Alignment(horizontal='center'))
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1

    date_cell = ws.cell(row=row, column=1, value=f"Exported: {date.today().isoformat()}")
    _apply_cell_style(date_cell, font=_subtitle_font, align=Alignment(horizontal='center'))
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1

    if is_cancelled_week:
        c = ws.cell(row=row, column=1, value=f"LECTURE CANCELLED — {cancel_note}")
        _apply_cell_style(c, font=Font(name='Cairo', bold=True, size=12, color='FF0000'),
                          align=Alignment(horizontal='center'),
                          fill=PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid'))
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1
    row += 1

    for col, header in enumerate(["#", "Student Name", "Status", "Note"], 1):
        c = ws.cell(row=row, column=col, value=header)
        _apply_cell_style(c, font=_header_font, fill=_header_fill, align=_header_align, border=_thin_border)
    row += 1

    for idx, r in enumerate(records, 1):
        status = r["status"] or "—"
        fill = _present_fill if status == 'present' else _absent_fill if status == 'absent' else _cancelled_fill if status == 'cancelled' else None
        c = ws.cell(row=row, column=1, value=idx); _apply_cell_style(c, font=_cell_font, align=_cell_align, border=_thin_border)
        c = ws.cell(row=row, column=2, value=r["name"]); _apply_cell_style(c, font=_cell_font, align=Alignment(horizontal='right', vertical='center'), border=_thin_border)
        c = ws.cell(row=row, column=3, value=_status_display.get(status, status)); _apply_cell_style(c, font=Font(name='Cairo', bold=True, size=11), align=_cell_align, fill=fill, border=_thin_border)
        c = ws.cell(row=row, column=4, value=r.get('note', '')); _apply_cell_style(c, font=_cell_font, align=Alignment(horizontal='right', vertical='center', wrap_text=True), border=_thin_border)
        row += 1

    row += 1
    present_count = sum(1 for r in records if r["status"] == 'present')
    absent_count  = sum(1 for r in records if r["status"] == 'absent')
    cancelled_count = sum(1 for r in records if r["status"] == 'cancelled')
    ws.cell(row=row, column=1, value="Summary:").font = Font(name='Cairo', bold=True, size=11)
    ws.cell(row=row, column=2, value=f"Present: {present_count}  |  Absent: {absent_count}  |  Cancelled: {cancelled_count}  |  Total: {len(records)}").font = _cell_font

    ws.column_dimensions['A'].width = 6; ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 15; ws.column_dimensions['D'].width = 40

    output = io.BytesIO(); wb.save(output); output.seek(0)
    export_type = "Cancelled" if is_cancelled_week else "Attendance"
    safe_subject = subject_name.replace(" ", "-")
    filename = f"{safe_subject}_W{week_number}_{export_type}_{date.today().isoformat()}.xlsx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/weekly-attendance/full
# ==============================
@export_bp.route("/weekly-attendance/full", methods=["GET"])
@jwt_required()
def export_full_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "").strip()
    if not subject_name:
        return jsonify({"success": False, "message": "يجب تحديد المادة"}), 400

    students = sorted(_get_all_docs('students'), key=lambda s: s.get('full_name', ''))
    raw_records = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name)
    ])

    att_map = {}
    for r in raw_records:
        sid = str(r['student_id'])
        if sid not in att_map:
            att_map[sid] = {}
        att_map[sid][r['week_number']] = r['status']

    hdr_font  = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
    hdr_fill  = PatternFill(start_color='1A1A2E', end_color='1A1A2E', fill_type='solid')
    hdr_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    thin_bdr  = Border(
        left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
    )
    cell_font  = Font(name='Cairo', size=11)
    cell_align = Alignment(horizontal='center', vertical='center')
    name_align = Alignment(horizontal='right', vertical='center')
    GREEN_FILL  = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    RED_FILL    = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    YELLOW_FILL = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "الحضور"
    ws.sheet_view.rightToLeft = True

    headers = ["اسم الطالب", "الفرقة", "المادة", "نسبة الحضور\nفي 14 أسبوع"] + [f"الأسبوع {w}" for w in range(1, 15)]
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = hdr_font; cell.fill = hdr_fill; cell.alignment = hdr_align; cell.border = thin_bdr
    ws.freeze_panes = "A2"

    for row_idx, student in enumerate(students, 2):
        sid = str(student['_id'])
        weeks_data = att_map.get(sid, {})
        scheduled = sum(1 for w in range(1, 15) if weeks_data.get(w) in ("present", "absent"))
        present_w  = sum(1 for w in range(1, 15) if weeks_data.get(w) == "present")
        pct = round(present_w / scheduled * 100, 2) if scheduled > 0 else None
        pct_display = f"{pct:.2f}%" if pct is not None else "—"

        c = ws.cell(row=row_idx, column=1, value=student.get('full_name', '—'))
        c.font = Font(name='Cairo', bold=True, size=11); c.alignment = name_align; c.border = thin_bdr

        c = ws.cell(row=row_idx, column=2, value=student.get('level', '—'))
        c.font = cell_font; c.alignment = cell_align; c.border = thin_bdr

        c = ws.cell(row=row_idx, column=3, value=subject_name)
        c.font = cell_font; c.alignment = cell_align; c.border = thin_bdr

        pct_color = '006100' if (pct is not None and pct >= 75) else ('9C0006' if pct is not None else '555555')
        c = ws.cell(row=row_idx, column=4, value=pct_display)
        c.font = Font(name='Cairo', bold=True, size=11, color=pct_color)
        c.alignment = cell_align; c.border = thin_bdr

        for w in range(1, 15):
            status = weeks_data.get(w)
            if status == "present":
                val, fill, fnt = "✓", GREEN_FILL,  Font(name='Cairo', bold=True, size=11, color='006100')
            elif status == "absent":
                val, fill, fnt = "✗", RED_FILL,    Font(name='Cairo', bold=True, size=11, color='9C0006')
            elif status == "cancelled":
                val, fill, fnt = "ملغية", YELLOW_FILL, Font(name='Cairo', bold=True, size=10, color='7B5800')
            else:
                val, fill, fnt = "—", None, Font(name='Cairo', size=10, color='AAAAAA')
            c = ws.cell(row=row_idx, column=w + 4, value=val)
            c.font = fnt; c.alignment = cell_align; c.border = thin_bdr
            if fill: c.fill = fill

    ws.column_dimensions['A'].width = 32; ws.column_dimensions['B'].width = 12
    ws.column_dimensions['C'].width = 22; ws.column_dimensions['D'].width = 16
    for w in range(1, 15):
        ws.column_dimensions[openpyxl.utils.get_column_letter(w + 4)].width = 9
    ws.row_dimensions[1].height = 36

    output = io.BytesIO(); wb.save(output); output.seek(0)
    safe_subject = "".join(ch if ch.isalnum() or ch in (" ", "_", "-") else "_" for ch in subject_name).strip().replace(" ", "_") or "Attendance"
    filename = f"attendance_{safe_subject}_{date.today().isoformat()}.xlsx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)

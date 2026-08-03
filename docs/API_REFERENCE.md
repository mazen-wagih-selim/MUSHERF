# API_REFERENCE.md
# Mushref-System-11 — Complete API Reference

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Base URL**: `http://localhost:5000`
> **Auth Header**: `Authorization: Bearer <JWT_TOKEN>`

---

## AUTH ENDPOINTS (`/auth/*`)

### `POST /auth/login`
- **Auth**: None (public)
- **Handler**: `routes/auth.py:login()`
- **Request**:
  ```json
  {"email": "string", "password": "string", "role": "doctor|student"}
  ```
- **Response 200**:
  ```json
  {"success": true, "token": "JWT...", "role": "doctor", "name": "Full Name", "photo_url": null}
  ```
- **Response 401**: Invalid credentials
- **Response 403**: Role mismatch (account exists but different role)
- **Tables**: `users`, `students`
- **Flow**: Searches `users` table for doctor/admin OR `students` table for student → Verify Werkzeug hash → Issue JWT with `{role, name, account_type}` claims.

---

### `POST /auth/forgot-password`
- **Auth**: None (public)
- **Handler**: `routes/password_reset.py:forgot_password()`
- **Request**:
  ```json
  {"email": "string", "delivery_method": "email|sms|whatsapp", "phone": "+20..."}
  ```
- **Response 200**: OTP sent successfully
- **Response 429**: Rate-limited (3 requests per 15 minutes)
- **Tables**: `users`, `students`, `password_resets`
- **Flow**: Find account → Rate limit check → Generate 6-digit OTP → SHA-256 hash → Store in `password_resets` → Deliver via SMTP/Twilio.

---

### `POST /auth/verify-otp`
- **Auth**: None (public)
- **Request**:
  ```json
  {"email": "string", "otp": "123456"}
  ```
- **Response 200**:
  ```json
  {"success": true, "reset_token": "uuid-..."}
  ```
- **Tables**: `password_resets`
- **Flow**: Find account → Find latest unexpired OTP record → Check attempts (<= 5) → Verify SHA-256 hash → Issue UUID reset token.

---

### `POST /auth/reset-password`
- **Auth**: None (public)
- **Request**:
  ```json
  {"reset_token": "uuid-...", "new_password": "string"}
  ```
- **Response 200**: Password updated
- **Tables**: `password_resets`, `users` or `students`
- **Flow**: Find reset record by token → Verify not used + not expired → Hash new password → Update correct table (`users` or `students`) → Invalidate all pending resets for account.

---

## DASHBOARD ENDPOINTS — DOCTOR (`/dashboard/*`)

### `GET /dashboard/me`
- **Auth**: JWT required
- **Handler**: `dashboard.py:get_me()`
- **Response**:
  ```json
  {"id": 1, "name": "Dr. Name", "email": "...", "role": "doctor", "subjects": [{"name": "Math", "display": "Math — Level 2"}]}
  ```
- **Tables**: `users`, `subjects`

---

### `GET /dashboard/stats`
- **Auth**: JWT (Doctor)
- **Handler**: `dashboard.py:get_stats()`
- **Response**:
  ```json
  {"total_students": 120, "present_today": 45, "absent_today": 75, "sessions_today": 2}
  ```
- **Tables**: `students`, `attendance_records`, `sessions`
- **Note**: Counts from `attendance_records` (NFC system), NOT the manual `attendance` table.

---

### `GET /dashboard/doctor/stats?subject=<name>`
- **Auth**: JWT (Doctor)
- **Handler**: `dashboard.py:get_doctor_stats()`
- **Response**:
  ```json
  {"total_students": 50, "avg_attendance_rate": 78.5, "at_risk_students": 7}
  ```
- **Tables**: `attendance`, `attendance_records`, `sessions`
- **Note**: Primary source is `attendance` (manual weekly). Falls back to `attendance_records` if no manual data.
- **At-risk definition**: Students with 3+ consecutive absent weeks in any subject.

---

### `GET /dashboard/doctor/at-risk-list?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"success": true, "data": [{"student_id": 1, "name": "...", "level": "2", "streak": 4, "subject": "Math"}]}
  ```
- **Tables**: `attendance`, `students`

---

### `GET /dashboard/weekly?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"labels": ["الأسبوع 1", ...], "present": [10, 8, ...], "absent": [5, 7, ...]}
  ```
- **Tables**: `attendance`
- **Note**: Always returns 14 weeks (weeks without data get 0 values).

---

### `GET /dashboard/absent-today`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"students": [...], "recent_subject": "Math", "subjects": ["Math", "Physics"]}
  ```
- **Tables**: `students`, `attendance_records`, `sessions`, `subjects`

---

### `POST /dashboard/notifications/send`
- **Auth**: JWT (Doctor/Admin)
- **Request**:
  ```json
  {"student_ids": [1, 2, 3], "subject": "Email subject", "body": "Email body [اسم الطالب]"}
  ```
- **Response**: `{"success": true, "message": "تم إرسال الإشعار لـ N طالب"}`
- **Tables**: `students`
- **Note**: Uses SMTP if configured. Falls back to simulation (console log) if not.

---

### `GET /dashboard/live-attendance`
- **Auth**: JWT (Doctor)
- **Response**: Array of last 50 scan records for doctor's sessions today.
- **Tables**: `attendance_records`, `students`, `sessions`

---

### `GET /dashboard/students?search=<term>`
- **Auth**: JWT (Doctor)
- **Response**: Full student list with attendance stats (total_sessions, attended_count, absences, attendance_pct, at_risk).
- **Tables**: `students`, `sessions`, `attendance_records`
- **⚠️ No pagination**: Returns all students.

---

### `POST /dashboard/students`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{name, email, password, nfc_uid}` (JSON or form-data)
- **Response**: `{"success": true, "id": <new_id>}`
- **Tables**: `students`

---

### `PUT /dashboard/students/<id>`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{name, email, nfc_uid}`
- **Tables**: `students`

---

### `DELETE /dashboard/students/<id>`
- **Auth**: JWT (Doctor/Admin)
- **Tables**: `students`, `attendance_records` (CASCADE DELETE in DB handles the rest)

---

### `GET /dashboard/ai-insights`
- **Auth**: JWT (Doctor)
- **Handler**: calls `generate_insights()` in `ai_engine.py`
- **Response**: `[{"student": "Name", "risk": 87, "level": "critical", "message": "..."}]`
- **Tables**: `students`, `sessions`, `attendance_records`
- **⚠️ N+1 correlated subqueries** per student.

---

### `GET /dashboard/schedule`
- **Auth**: JWT
- **Response**: Grouped by day: `{"السبت": [{subject, group, doctor, slot, start, end, hall, attendance_rate}]}`
- **Tables**: `schedule`, `users`, `attendance_records`, `students`
- **Note**: Returns `{}` silently if `schedule` table does not exist.

---

### `GET /dashboard/reports?from=&to=&subject=`
- **Auth**: JWT (Doctor)
- **Response**: `{summary: {total_sessions, total_students, present_pct, absent_pct}, students: [...], subjects: [...]}`
- **Tables**: `sessions`, `students`, `attendance_records`

---

### `GET /dashboard/current-session`
- **Auth**: JWT (Doctor)
- **Response**: `{session_id, subject, started_at, week_number, doctor_id}` or `{session_id: null}`
- **Tables**: `sessions`
- **⚠️ Side effect**: Auto-closes sessions open longer than 8 hours (mutates DB in GET request).

---

### `POST /dashboard/sessions/start`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject: "Math", week_number: 3}`
- **Response**: `{success: true, session_id: N}`
- **Tables**: `sessions`
- **Idempotent**: Returns existing session_id if one already active today.

---

### `POST /dashboard/sessions/end`
- **Auth**: JWT (Doctor/Admin)
- **Response**: `{success: true, subject: "Math", warnings: [...]}`
- **Tables**: `sessions`, `attendance`
- **Side effect**: Calls `check_consecutive_absence()` for each student in subject — may add warning objects to response.

---

### `GET /dashboard/grade-components?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**: `{"success": true, "components": [{id, component_name, max_score}]}`
- **Tables**: `grade_components`

---

### `POST /dashboard/grade-components`
- **Auth**: JWT (Doctor)
- **Request**: `{subject_name, component_name, max_score}`
- **Tables**: `grade_components`

---

### `DELETE /dashboard/grade-components/<id>`
- **Auth**: JWT (Doctor)
- **Tables**: `grade_components` (CASCADE deletes from `student_grades`)

---

### `GET /dashboard/grades?subject=<name>`
- **Auth**: JWT (Doctor/Admin)
- **Response**: `{students: [...], subjects: [...], current_subject: "Math", components: [...]}`
- **Tables**: `subjects`, `grade_components`, `students`, `student_grades`

---

### `POST /dashboard/grades`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{grades: [{student_id, component_id, score}]}`
- **Tables**: `student_grades` (INSERT ... ON DUPLICATE KEY UPDATE)

---

### `GET /dashboard/attendance?subject=<name>&week=<N>`
- **Auth**: JWT (Doctor)
- **Response**: Attendance data for a specific week.
- **Tables**: `attendance`, `students`

---

### `POST /dashboard/attendance`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject_name, week_number, student_id, status: "present|absent|cancelled", note}`
- **Tables**: `attendance` (INSERT ... ON DUPLICATE KEY UPDATE)

---

### `POST /dashboard/attendance/cancel`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject_name, week_number, note}`
- **Effect**: Sets ALL students to 'cancelled' for that subject/week.
- **Tables**: `attendance`, `students`

---

## DASHBOARD ENDPOINTS — STUDENT (`/dashboard/student/*`)

### `GET /dashboard/student/me`
- **Auth**: JWT (Student)
- **Response**:
  ```json
  {"user": {...}, "stats": {total_sessions, attended, attendance_rate}, "subjects": [{subject, total, attended}], "log": [...]}
  ```
- **Tables**: `students`, `sessions`, `attendance_records`, `subjects`

---

### `GET /dashboard/student/schedule`
- **Auth**: JWT (Student)
- **Response**: Same format as `/dashboard/schedule` (reuses doctor schedule endpoint)
- **Tables**: `schedule`, `users`

---

### `GET /dashboard/student/attendance?subject=<name>`
- **Auth**: JWT (Student)
- **Response**: `{"success": true, "records": {1: {"status": "present"}, 2: {...}, ...}}`
- **Tables**: `sessions`, `attendance_records`
- **⚠️ BUG**: Active definition (4th definition at line 1073) queries non-existent `user_id` column in `students`. Returns 500 for all requests.

---

### `GET /dashboard/student/grades`
- **Auth**: JWT (Student)
- **Response**: `{"grades": [{subject, doctor_name, components: [{name, score, max}], total, total_max}]}`
- **Tables**: `student_grades`, `grade_components`, `users`

---

### `POST /dashboard/student/me/photo`
- **Auth**: JWT (Student)
- **Request**: `multipart/form-data` with `photo` field
- **Response**: `{"success": true, "photo_url": "/static/uploads/..."}`
- **Tables**: `students`

---

## NFC ENDPOINTS

### `POST /nfc/scan`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{"nfc_uid": "ABCD1234", "session_id": 5}`
- **Response 200**: `{"success": true, "message": "تم تسجيل حضور Name", "student_name": "Name"}`
- **Response 409**: `{"success": false, "message": "مسجل مسبقاً", "duplicate": true}`
- **Tables**: `students`, `sessions`, `attendance_records`
- **Idempotency**: Guaranteed by `INSERT IGNORE` + DB `UNIQUE(student_id, session_id)`

---

## EXPORT ENDPOINTS (`/export/*`)

### `GET /export/attendance/<session_id>`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file download (`.xlsx`)
- **Tables**: `attendance_records`, `students`, `sessions`

### `GET /export/current`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file of current session (delegates to above)

### `GET /export/at-risk-word`
- **Auth**: JWT (Doctor/Admin)
- **Query**: `?subject=<name>` (optional)
- **Response**: Word document (`.docx`) of at-risk students

### `GET /export/weekly-attendance?subject=X&week=N`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file of single week attendance

### `GET /export/weekly-attendance/full?subject=X`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file — full 14-week attendance grid (students × weeks)

---

## SYSTEM ENDPOINTS

### `GET /`
- **Auth**: None
- **Response**: Serves `frontend/templates/index.html`

### `GET /health`
- **Auth**: None
- **Response**: `{"status": "ok"}`

### `GET /static/uploads/<filename>`
- **Auth**: None
- **Response**: Serves uploaded student/doctor photos

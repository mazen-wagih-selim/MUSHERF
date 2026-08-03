# DEPENDENCY_GRAPH.md
# Mushref-System-11 — Complete Dependency Graph

> **Generated**: 2026-04-28 | **AI Agent Phase**: 1 of 4
> **Purpose**: Exhaustive inter-file dependency map for safe modification planning.

---

## 1. IMPORT DEPENDENCY TREE

```
app.py
  ├── IMPORTS: config.py            [get_config()]
  ├── IMPORTS: routes/auth.py       [auth_bp]
  ├── IMPORTS: routes/dashboard.py  [dashboard_bp]
  ├── IMPORTS: routes/export.py     [export_bp]
  ├── IMPORTS: routes/nfc.py        [nfc_bp]
  └── IMPORTS: routes/password_reset.py [password_reset_bp]

routes/auth.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: flask_jwt_extended   [create_access_token]

routes/dashboard.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: models/ai_engine.py  [generate_insights()]
  └── IMPORTS: config.py            [Config.EMAIL_*] (inline, at call time)

routes/export.py
  └── IMPORTS: models/attendance.py [get_db()]

routes/nfc.py
  └── IMPORTS: models/attendance.py [record_attendance()]

routes/password_reset.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: config.py            [Config.*] (inline, at call time)

models/attendance.py
  └── IMPORTS: mysql.connector      [raw TCP connection]

models/ai_engine.py
  └── IMPORTS: math                 [math.exp() for sigmoid]

config.py
  └── IMPORTS: os                   [os.environ.get()]
```

---

## 2. ROUTE-TO-MODEL DEPENDENCY MAP

| Route File | Models Called | DB Tables Accessed |
|---|---|---|
| `auth.py` | `get_db()` | `users`, `students` |
| `dashboard.py` | `get_db()`, `generate_insights()` | `users`, `students`, `subjects`, `sessions`, `attendance_records`, `attendance`, `grade_components`, `student_grades`, `schedule` |
| `export.py` | `get_db()` | `students`, `sessions`, `attendance_records`, `attendance`, `grade_components`, `student_grades` |
| `nfc.py` | `record_attendance()` | `students`, `sessions`, `attendance_records` |
| `password_reset.py` | `get_db()` | `users`, `students`, `password_resets` |

---

## 3. FRONTEND → BACKEND CALL MAP

```
app.js:apiFetch()
  ├── POST  /auth/login               → routes/auth.py:login()
  ├── POST  /auth/forgot-password     → routes/password_reset.py:forgot_password()
  ├── POST  /auth/verify-otp          → routes/password_reset.py:verify_otp()
  ├── POST  /auth/reset-password      → routes/password_reset.py:reset_password()
  │
  ├── GET   /dashboard/me             → routes/dashboard.py:get_me()
  ├── GET   /dashboard/stats          → routes/dashboard.py:get_stats()
  ├── GET   /dashboard/doctor/stats   → routes/dashboard.py:get_doctor_stats()
  ├── GET   /dashboard/doctor/at-risk-list → routes/dashboard.py:get_at_risk_list()
  ├── GET   /dashboard/weekly         → routes/dashboard.py:get_weekly()
  ├── GET   /dashboard/absent-today   → routes/dashboard.py:get_absent_today()
  ├── POST  /dashboard/notifications/send → routes/dashboard.py:send_notifications()
  ├── GET   /dashboard/live-attendance → routes/dashboard.py:get_live_attendance()
  ├── GET   /dashboard/students        → routes/dashboard.py:get_students()
  ├── GET   /dashboard/students/summary → routes/dashboard.py:get_students_summary()
  ├── POST  /dashboard/students        → routes/dashboard.py:add_student()
  ├── PUT   /dashboard/students/<id>   → routes/dashboard.py:edit_student()
  ├── DELETE /dashboard/students/<id>  → routes/dashboard.py:delete_student_api()
  ├── GET   /dashboard/ai-insights     → routes/dashboard.py:get_ai_insights()
  ├── GET   /dashboard/schedule        → routes/dashboard.py:get_schedule()
  ├── GET   /dashboard/reports         → routes/dashboard.py:get_reports()
  ├── GET   /dashboard/current-session → routes/dashboard.py:get_current_session()
  ├── POST  /dashboard/sessions/start  → routes/dashboard.py:start_session()
  ├── POST  /dashboard/sessions/end    → routes/dashboard.py:end_session()
  ├── GET   /dashboard/grade-components → routes/dashboard.py:get_grade_components()
  ├── POST  /dashboard/grade-components → routes/dashboard.py:add_grade_component()
  ├── DELETE /dashboard/grade-components/<id> → routes/dashboard.py:delete_grade_component()
  ├── GET   /dashboard/grades          → routes/dashboard.py:get_grades()
  ├── POST  /dashboard/grades          → routes/dashboard.py:save_grades_batch()
  ├── GET   /dashboard/attendance      → routes/dashboard.py:get_attendance_week()
  ├── POST  /dashboard/attendance      → routes/dashboard.py:save_attendance()
  ├── POST  /dashboard/attendance/cancel → routes/dashboard.py:cancel_week()
  ├── GET   /dashboard/me (PUT)        → routes/dashboard.py:update_me()
  │
  ├── GET   /dashboard/student/me      → routes/dashboard.py:get_my_data()
  ├── GET   /dashboard/student/schedule → routes/dashboard.py:get_student_schedule()
  ├── GET   /dashboard/student/attendance → routes/dashboard.py:get_student_attendance()
  ├── GET   /dashboard/student/grades  → routes/dashboard.py:get_student_grades()
  ├── POST  /dashboard/student/me/photo → routes/dashboard.py:upload_student_photo()
  │
  ├── POST  /nfc/scan                  → routes/nfc.py:scan()
  │
  ├── GET   /export/attendance/<id>    → routes/export.py:export_attendance()
  ├── GET   /export/current            → routes/export.py:export_current_session()
  ├── GET   /export/at-risk-word       → routes/export.py:export_at_risk_word()
  ├── GET   /export/weekly-attendance  → routes/export.py:export_weekly_attendance()
  └── GET   /export/weekly-attendance/full → routes/export.py:export_full_attendance()
```

---

## 4. DATABASE TABLE DEPENDENCY MAP

```
users
  ├── REFERENCED BY: sessions.doctor_id (FK)
  ├── REFERENCED BY: subjects.doctor_id (FK)
  ├── REFERENCED BY: schedule.doctor_id (FK, nullable)
  ├── REFERENCED BY: attendance.doctor_id (FK)
  ├── REFERENCED BY: grade_components.doctor_id (FK)
  └── REFERENCED BY: password_resets.user_id (FK, nullable)

students
  ├── REFERENCED BY: attendance_records.student_id (FK, CASCADE DELETE)
  ├── REFERENCED BY: attendance.student_id (FK, CASCADE DELETE)
  ├── REFERENCED BY: student_grades.student_id (FK, CASCADE DELETE)
  └── REFERENCED BY: password_resets.student_id (FK, nullable, CASCADE DELETE)

sessions
  ├── DEPENDS ON: users (doctor_id FK)
  └── REFERENCED BY: attendance_records.session_id (FK, CASCADE DELETE)

grade_components
  ├── DEPENDS ON: users (doctor_id FK)
  └── REFERENCED BY: student_grades.component_id (FK, CASCADE DELETE)

attendance        [manual weekly — doctor-managed]
  ├── DEPENDS ON: students (student_id FK)
  └── DEPENDS ON: users (doctor_id FK)

attendance_records [automatic NFC — event log]
  ├── DEPENDS ON: students (student_id FK)
  └── DEPENDS ON: sessions (session_id FK)
```

---

## 5. CONFIG PROPAGATION MAP

```
config.py:Config class
  ├── DB credentials  → attendance.py:get_db() [reads os.environ directly, NOT from Config]
  │   ⚠️ Config class DB values are NOT used by routes — only by migration scripts
  │   ⚠️ Routes read os.environ directly via get_db()
  │
  ├── JWT settings    → app.py:JWTManager(app)
  │
  ├── EMAIL_*         → dashboard.py:send_notifications() [inline import of Config]
  │                  → password_reset.py:send_otp_email() [inline import of Config]
  │
  └── TWILIO_*        → password_reset.py:send_otp_sms/whatsapp() [inline import of Config]
```

> ⚠️ **Critical Config Duality**: `attendance.py:get_db()` reads DB credentials directly
> from `os.environ` (not from `Config` class). This means `Config.MYSQL_*` values
> are only used by migration scripts. Routes always use environment variables.

---

## 6. RISK PROPAGATION: "What breaks if X changes?"

| If You Change | What Breaks |
|---|---|
| `attendance.py:get_db()` signature | ALL routes fail (100% breakage) |
| `attendance.py:record_attendance()` | NFC scan system fails |
| `auth.py:login()` JWT claims structure | `dashboard.py:get_jwt()` claim reads fail |
| Any `dashboard.py` route URL | `app.js:apiFetch()` calls 404 |
| Any `index.html` DOM element ID | `app.js` querySelector fails silently |
| `apiFetch()` signature in `app.js` | All API calls in `app.js` fail |
| `localStorage` key names | Session state lost on page reload |
| `schema.sql` table column names | ALL raw SQL queries fail with column not found |
| `attendance` table UNIQUE constraint | NFC idempotency protection destroyed |
| `attendance_records` UNIQUE constraint | Double-scan protection destroyed |
| `sessions.status` ENUM values | Session lifecycle logic breaks |

---

## 7. EXTERNAL DEPENDENCY INVENTORY

| Dependency | Source | Required? | Failure Mode |
|---|---|---|---|
| MySQL server | Local/Remote | ✅ REQUIRED | All API calls fail with 500 |
| SMTP server | Config optional | ❌ Optional | Simulation mode (logs only) |
| Twilio API | Config optional | ❌ Optional | Simulation mode (logs only) |
| Chart.js | CDN | Frontend | Charts don't render |
| Font Awesome | CDN | Frontend | Icons become text |
| Google Fonts | CDN | Frontend | Font fallback to system |

---

## 8. PYTHON PACKAGE DEPENDENCIES

```
requirements.txt critical packages:
  flask>=2.x                  → Web framework
  flask-jwt-extended>=4.x     → JWT token management
  flask-cors>=3.x             → CORS middleware
  mysql-connector-python>=8.x → Raw SQL connection
  werkzeug>=2.x               → Password hashing + file security
  openpyxl>=3.x               → Excel export
  python-docx>=0.x            → Word document export
  twilio                      → OTP SMS/WhatsApp (optional)
```

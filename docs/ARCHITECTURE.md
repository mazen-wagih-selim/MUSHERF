# ARCHITECTURE.md
# Mushref-System-11 — System Architecture

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Purpose**: Complete architectural reference for autonomous AI agents.

---

## 1. SYSTEM TOPOLOGY

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER                             │
│  Browser → index.html (served by Flask)                     │
│  ├── style.css          (77KB — all styles)                 │
│  ├── app.js             (145KB — all JS logic)              │
│  └── NFC Reader         (keyboard emulation → app.js)       │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP REST (JSON)
                      │ Authorization: Bearer <JWT>
┌─────────────────────▼───────────────────────────────────────┐
│                    API LAYER                                │
│  Flask (port 5000) — app.py                                 │
│  ├── /auth/*            (auth.py, password_reset.py)        │
│  ├── /dashboard/*       (dashboard.py — 2258 lines)         │
│  ├── /export/*          (export.py)                         │
│  └── /nfc/*             (nfc.py)                            │
└─────────────────────┬───────────────────────────────────────┘
                      │ mysql.connector (Raw SQL)
                      │ New TCP connection per request
┌─────────────────────▼───────────────────────────────────────┐
│                  DATABASE LAYER                             │
│  MySQL 8+ — mushref_db                                      │
│  ├── users              (doctors + admins)                  │
│  ├── students           (student accounts — separate table) │
│  ├── subjects           (courses per doctor)                │
│  ├── sessions           (lecture instances)                 │
│  ├── attendance_records (NFC auto-attendance log)           │
│  ├── attendance         (manual weekly attendance 1–14)     │
│  ├── grade_components   (dynamic grade schema per subject)  │
│  ├── student_grades     (actual student scores)             │
│  ├── schedule           (weekly lecture timetable)          │
│  └── password_resets    (OTP tokens — dual-table support)   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. REQUEST LIFECYCLE

```
1. User Action in Browser (click, form submit, NFC scan)
        ↓
2. app.js event handler fires
        ↓
3. apiFetch(path, options) called
   - Adds: Content-Type: application/json
   - Adds: Authorization: Bearer <TOKEN from localStorage>
        ↓
4. fetch() sends HTTP request to Flask (localhost:5000)
        ↓
5. Flask routes to matching Blueprint endpoint
        ↓
6. @jwt_required() decorator intercepts
   - Validates JWT signature and expiry
   - Populates get_jwt_identity() and get_jwt() claims
        ↓
7. Route handler executes:
   a. Reads request.get_json() or request.args
   b. Calls get_db() → new mysql.connector connection
   c. Opens cursor(dictionary=True)
   d. Executes parameterized SQL (%s placeholders)
   e. Fetches results
        ↓
8. try/finally ensures:
   cursor.close()
   db.close()
        ↓
9. return jsonify(result), status_code
        ↓
10. apiFetch() receives JSON response
    - Non-OK status → throws Error(data.message)
    - OK → returns data object
        ↓
11. Caller in app.js updates DOM via innerHTML or element.textContent
```

---

## 3. AUTHENTICATION LIFECYCLE

```
LOGIN FLOW:
  1. User fills form → selects role tab (doctor/student)
  2. app.js:doLogin() → POST /auth/login {email, password, role}
  3. auth.py:login():
     a. If role='doctor/admin' → query users table
     b. If role='student'      → query students table
     c. If role absent         → check users first, then students
     d. werkzeug.check_password_hash() compares
     e. JWT created: identity=str(user_id),
                     claims={role, name, account_type}
  4. Response: {success, token, role, name}
  5. app.js stores:
     - localStorage['mushref_token'] = token
     - localStorage['mushref_user']  = JSON.stringify({role, name})
  6. Dashboard rendered based on role

TOKEN USAGE:
  - Every subsequent request: Authorization: Bearer <token>
  - get_jwt_identity() → user/student ID (string)
  - get_jwt()['role'] → 'doctor' | 'admin' | 'student'
  - get_jwt()['account_type'] → 'user' | 'student'
  - Token expires after 24 hours

LOGOUT FLOW:
  1. app.js:doLogout()
  2. localStorage.removeItem('mushref_token')
  3. localStorage.removeItem('mushref_user')
  4. Show login page
  (No server-side token invalidation — JWT is stateless)
```

---

## 4. NFC ATTENDANCE LIFECYCLE

```
HARDWARE SETUP:
  NFC Reader is configured in keyboard-emulation mode.
  When a card is scanned, it types the UID as keystrokes
  then presses Enter (or sends a special terminator).

FRONTEND CAPTURE:
  1. document.addEventListener('keydown') buffers characters
  2. Characters accumulate in nfcBuffer string
  3. When Enter detected or buffer is long enough:
     → triggers submitNfcScan(nfcBuffer)
  4. nfcBuffer cleared, nfcTimer reset

API DISPATCH:
  5. POST /nfc/scan {nfc_uid: <buffer>, session_id: <currentSessionId>}
  6. nfc.py validates doctor/admin role
  7. Calls attendance.py:record_attendance(nfc_uid, session_id)

BACKEND LOGIC (record_attendance):
  Step 1: SELECT student by student_uid → students table
  Step 2: SELECT session by session_id → sessions table
  Step 3: Reject if session.status != 'active'
  Step 4: Check UNIQUE(student_id, session_id) → attendance_records
  Step 5: Check UNIQUE subject+week across all sessions (Phase 3 rule)
  Step 6: INSERT IGNORE INTO attendance_records (race-condition safe)
  Step 7: Check cursor.rowcount — if 0, it was a race-condition duplicate

RESPONSE:
  8. {success, message, student_name, student_photo}
  9. Frontend:
     - Success → green toast + success beep (880Hz → 1100Hz)
     - Duplicate → yellow toast + duplicate beep (400Hz × 2)
     - Error → red toast + error beep (300Hz sawtooth)
     - Live attendance feed updates via polling
```

---

## 5. DATABASE ARCHITECTURE

### Dual Attendance System Design
```
Two completely independent attendance tracking systems coexist:

System A — NFC Automatic:
  sessions → attendance_records
  (Event log. Immutable once written. NFC-driven.)
  Rule: One record per student per session.

System B — Manual Weekly:
  attendance (14-week table)
  (Editable state. Doctor-managed. Week 1–14.)
  Rule: One row per {student, subject, week, doctor}.
  Values: present | absent | cancelled

These systems are NOT synchronized automatically.
Both are queried independently for different dashboard sections.
```

### Schema Relationship Map
```
users ─────────────────────────┐
  │ (doctor_id FK)             │
  ▼                            ▼
subjects            grade_components
  │                      │
  │                      ▼ (component_id FK)
  │                 student_grades
  │                      │
  ▼                      │ (student_id FK)
sessions ──────────┐     │
  │ (session_id FK)│     ▼
  ▼                │   students ──────────────────┐
attendance_records ┘     │ (student_id FK)        │
                         ▼                        │
                      attendance               password_resets
                   (manual weekly)        (student_id or user_id)
```

---

## 6. EXPORT SYSTEM ARCHITECTURE

```
export.py generates files entirely in memory (BytesIO):

/export/attendance/<session_id>:
  → SQL JOIN: attendance_records + students + sessions
  → openpyxl: Build styled workbook
  → send_file(BytesIO, as_attachment=True)

/export/at-risk-word:
  → SQL: attendance table
  → Python: consecutive absence detection
  → python-docx: Build Word table
  → send_file(BytesIO, as_attachment=True)

/export/weekly-attendance?subject=X&week=N:
  → SQL: students LEFT JOIN attendance
  → openpyxl: Single week summary
  → send_file()

/export/weekly-attendance/full?subject=X:
  → SQL: All students + all 14 weeks of attendance
  → openpyxl: Grid (students × weeks)
  → send_file()

All exports:
  - Never touch disk (BytesIO stream)
  - Require doctor/admin role
  - File named: [Subject]_[Type]_[Date].xlsx/docx
```

---

## 7. AI ENGINE ARCHITECTURE

```
models/ai_engine.py — Deprivation Risk Predictor

AttendancePredictorNN:
  - Architecture: Single-layer Feed-Forward Perceptron
  - Activation: Sigmoid function
  - Weights: Hardcoded (not trained dynamically)
    w1 = 6.8 (absence impact)
    w2 = 2.4 (late impact)
    bias = -4.0

generate_insights(students):
  Input: List of {name, total_sessions, absences, lates}
  For each student:
    absence_ratio = absences / total_sessions
    late_ratio = lates / total_sessions
    z = (absence_ratio × 6.8) + (late_ratio × 2.4) - 4.0
    risk_pct = sigmoid(z) × 100
  
  Output thresholds:
    risk >= 85% → level: "critical"
    risk >= 60% → level: "warning"
    risk < 60%  → not included in output

  Sorted: highest risk first
  Called by: GET /dashboard/ai-insights
```

---

## 8. FRONTEND RENDERING ARCHITECTURE

```
Single Page Application — No framework.

Page Structure:
  index.html contains ALL pages as hidden divs.
  Only one div is visible at a time.

Navigation:
  showStudentPage(pageId) / showPage(pageId):
    → Remove 'active' class from all .page divs
    → Add 'active' class to target div

State Management:
  All state lives in:
    - localStorage (persistent across reload)
    - JS global variables (session only):
      TOKEN, CURRENT_USER, currentRole,
      currentSessionId, lineChartInst, donutChartInst,
      nfcBuffer, nfcTimer, nfcReadingEnabled,
      sessionTimerInterval, sessionStartTime

DOM Update Strategy:
  - Imperative: element.innerHTML = generated_html_string
  - No Virtual DOM
  - No reactive bindings
  - Charts via Chart.js on <canvas> elements

Bilingual System:
  t(ar, en) → returns Arabic or English string
  based on localStorage['mushref_lang']
  Language switch triggers manual re-render.
```

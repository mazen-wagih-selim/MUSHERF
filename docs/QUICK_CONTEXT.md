# QUICK_CONTEXT.md
# Mushref-System-11 — Ultra-Dense AI Context Node

> **Generated**: 2026-04-28 | **Format**: Maximum density, AI-optimized
> **Purpose**: Allow an LLM to understand the full system in one read.

---

## SYSTEM IDENTITY
```
Name: Mushref-System-11
Type: Academic attendance + grade management platform
Users: Doctors (faculty) + Students
Stack: Flask + Vanilla JS SPA + MySQL + JWT
Hardware: NFC card reader (keyboard-emulation mode)
Port: 5000 | Entry: backend/app.py | Served: /
Language: Arabic UI (bilingual AR/EN toggle)
```

---

## EXECUTION ORDER (STARTUP)
```
1. python app.py
2. config.py:get_config() → loads env vars for JWT/DB/SMTP/Twilio
3. Flask app created → CORS(*) + JWTManager configured
4. Blueprints registered: /auth, /dashboard, /export, /nfc
5. Static folder: frontend/static → /static/*
6. index.html served at GET /
7. Browser loads index.html → app.js → style.css
8. app.js: reads localStorage → shows login or dashboard
```

---

## CRITICAL REQUEST PATH
```
User action
→ app.js:apiFetch('/path', opts)           [adds Bearer JWT header]
→ Flask Blueprint route @jwt_required()    [validates JWT]
→ get_jwt_identity() + get_jwt()['role']   [extract user ID + role]
→ get_db() → new TCP connection            [NO connection pooling]
→ cursor(dictionary=True)                  [returns dicts not tuples]
→ cursor.execute("SQL %s", (params,))     [parameterized only — safe]
→ try: ... except: db.rollback() ... finally: cursor.close()+db.close()
→ return jsonify(data), status_code
→ app.js processes response → updates DOM via innerHTML
```

---

## AUTHENTICATION PATH
```
POST /auth/login {email, password, role}
→ role='doctor' → query users table
→ role='student' → query students table
→ werkzeug.check_password_hash(hash, password)
→ create_access_token(identity=str(id), additional_claims={role, name, account_type})
→ {token, role, name} → localStorage['mushref_token'] + localStorage['mushref_user']

JWT claims used throughout:
  get_jwt_identity()      → str(user_id) or str(student_id)
  get_jwt()['role']       → 'doctor'|'admin'|'student'
  get_jwt()['account_type'] → 'user'|'student'
  TTL: 24 hours | No server-side blacklist
```

---

## NFC SCAN PATH
```
NFC card tapped → Reader types UID as keystrokes → Enter
→ app.js keydown listener buffers chars (100ms timeout)
→ if Enter + buffer.length >= MIN → submitNfcScan(buffer)
→ POST /nfc/scan {nfc_uid, session_id: currentSessionId}
→ nfc.py → role check → record_attendance(uid, session_id)
→ attendance.py:
    1. Find student by student_uid
    2. Verify session is 'active'
    3. Check UNIQUE(student_id, session_id) → if exists: return duplicate
    4. Check subject+week uniqueness across sessions
    5. INSERT IGNORE INTO attendance_records → commit
    6. Return {success, message, student_name}
→ app.js: toast + beep + refresh live feed
```

---

## TWO ATTENDANCE SYSTEMS (NEVER CONFUSE THEM)
```
attendance_records:  NFC auto-log     | session_id FK | UNIQUE(student,session)      | INSERT IGNORE | Immutable
attendance:          Manual 14-week   | week_number   | UNIQUE(student,subject,week,doctor) | ON DUPLICATE KEY UPDATE | Editable

Stats source:
  Today/live stats → attendance_records (NFC)
  Weekly charts    → attendance (manual)
  Reports          → attendance_records (NFC)
  At-risk calc     → attendance (manual, consecutive weeks)
```

---

## DATABASE SCHEMA SUMMARY
```
users          → doctors/admins (role ENUM: admin|doctor)
students       → student accounts (student_uid=NFC card UID)
subjects       → courses per doctor (doctor_id FK)
sessions       → lecture instances (status: active|completed)
attendance_records → NFC scan log (session_id FK, UNIQUE student+session)
attendance     → manual weekly (week 1-14, status: present|absent|cancelled)
grade_components → dynamic grade schema (doctor defines: Midterm 30pts, etc.)
student_grades → actual scores (INSERT ON DUPLICATE KEY UPDATE)
schedule       → weekly timetable (may not exist → handled gracefully)
password_resets → OTP tokens (SHA-256 hash, 5min TTL, 5 attempts max)
```

---

## FRONTEND STATE
```
localStorage (persistent):
  mushref_token → JWT string
  mushref_user  → JSON {role, name}
  mushref_lang  → 'ar'|'en'
  mushref_theme → 'dark'|'light'

JS globals (session only):
  TOKEN, CURRENT_USER, currentRole
  currentSessionId, nfcBuffer, nfcReadingEnabled
  lineChartInst, donutChartInst (Chart.js instances)
  sessionTimerInterval, sessionStartTime

Navigation: Toggle .active CSS class on hidden div pages
DOM updates: element.innerHTML = generated_html_string (imperative)
Translation: t(ar, en) → reads getLang() at call time
```

---

## AI ENGINE (PERCEPTRON)
```
z = (absence_ratio × 6.8) + (late_ratio × 2.4) - 4.0
risk = sigmoid(z) × 100

Thresholds: >=85% critical | >=60% warning
Source data: attendance_records (NFC) NOT attendance (manual)
N+1 problem: correlated subqueries per student
```

---

## EXPORT SYSTEM
```
All exports: BytesIO (in-memory) → send_file()
No disk writes | Require doctor/admin role
attendance/<session_id>: NFC session → Excel
at-risk-word: consecutive absences → Word docx
weekly-attendance?subject&week: single week → Excel
weekly-attendance/full?subject: 14-week grid → Excel
```

---

## KNOWN PRODUCTION BUGS
```
BUG-001 (CRITICAL): /dashboard/student/attendance → 500
  Cause: get_student_attendance() defined 4x in dashboard.py lines 967–1125
  Active definition (last) queries non-existent students.user_id column
  Fix: Keep first definition (lines 967-1002), remove the other 3

BUG-002 (MEDIUM): GET /dashboard/current-session has DB write side effect
  Cause: Auto-closes sessions >8h old inside GET handler
  Impact: HTTP caching layers may skip the write

BUG-003 (LOW): export_current_session() potential connection leak
  Cause: Outer function's cursors not in try/finally before delegating
```

---

## DEPENDENCY CHAIN (MODIFICATION RISK)
```
attendance.py [get_db()]
  ↑ ALL routes depend on this — most dangerous file
  ↑ Never change function signature or return type

dashboard.py [2258 lines, GOD OBJECT]
  → get_db(), generate_insights(), Config.EMAIL_*
  ↑ Syntax error here breaks ALL dashboard endpoints

app.js [3408 lines, GOD OBJECT]
  → apiFetch(), Chart.js, Web Audio API, localStorage
  ↑ Syntax error breaks ENTIRE frontend

index.html [all HTML]
  ↔ app.js — DOM IDs must match exactly
  ↑ ID renames break JS silently
```

---

## GLOSSARY
```
NFC UID         → student_uid: unique card identifier string
Session         → A lecture instance (sessions table)
Week            → Academic week number 1–14 (not calendar week)
attendance_records → NFC auto-log table
attendance      → Manual weekly tracking table (DIFFERENT table!)
account_type    → JWT claim: 'user' (doctor) or 'student'
role            → JWT claim: 'doctor', 'admin', or 'student'
get_db()        → The single DB connection factory (attendance.py)
at-risk         → Student with 3+ consecutive absent weeks in one subject
INSERT IGNORE   → NFC idempotency mechanism (prevents duplicates on race condition)
t(ar, en)       → Translation helper function in app.js
apiFetch()      → Central API fetch wrapper with JWT injection
GOD OBJECT      → File with too many responsibilities (dashboard.py, app.js)
```

---

## TOP INVARIANTS (NEVER BREAK)
```
1. INSERT IGNORE in record_attendance()
2. UNIQUE KEY unique_student_session in attendance_records
3. UNIQUE KEY unique_student_subject_week_doctor in attendance
4. JWT claims: {role, name, account_type}
5. localStorage keys: mushref_token, mushref_user, mushref_lang, mushref_theme
6. try/finally for every get_db() call
7. schema.sql is reference-only, never destructively executed
8. API endpoint URLs never renamed without frontend update
9. DOM IDs never renamed without JS update
10. Dual-table auth (users + students both supported)
```

---

## SAFE vs UNSAFE CHANGES
```
SAFE (additive):
  + New API endpoint        + New DB table/column     + New CSS class
  + New JS function         + Better logging           + Defensive validation
  + New export format       + Documentation            + Performance index

UNSAFE (breaking):
  - Rename route URL        - Change JWT claims        - Drop DB constraint
  - Rename DOM ID           - Modify apiFetch()        - Change status ENUMs
  - Remove try/finally      - Run schema.sql on prod   - Change localStorage keys
  - Rename response keys    - Modify UNIQUE keys       - Change subject_name column
```

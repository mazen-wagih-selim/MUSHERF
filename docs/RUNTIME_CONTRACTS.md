# RUNTIME_CONTRACTS.md
# Mushref-System-11 — Runtime Contracts

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Definition**: Runtime contracts are behavioral guarantees that every component must uphold at runtime. Violating a contract is equivalent to introducing a bug.

---

## 1. `get_db()` CONTRACT

```
Pre-conditions:
  - MySQL server is running and reachable
  - Environment variables DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME are set
    (defaults: localhost, 3306, root, '', mushref_db)

Post-conditions:
  - Returns an active mysql.connector connection
  - Connection charset is utf8mb4 / utf8mb4_unicode_ci

Invariants:
  - Caller MUST call cursor.close() and db.close() in a finally block
  - Caller MUST call db.rollback() on exception before closing

Failure behavior:
  - Raises Exception with message logged to ERROR level
  - Caller should catch and return HTTP 500

Side effects:
  - Opens a new TCP connection to MySQL (no pooling)
```

---

## 2. `record_attendance(nfc_uid, session_id)` CONTRACT

```
Pre-conditions:
  - nfc_uid: non-empty string matching a student's student_uid in DB
  - session_id: valid integer ID of an existing session
  - The session must exist and have status='active'

Post-conditions:
  - Success: exactly one row exists in attendance_records for (student_id, session_id)
  - Duplicate: no new row created; duplicate flag returned
  - Failure: no row created; error message returned

Invariants:
  - IDEMPOTENT: calling this function N times with same inputs → same DB state
  - Race-condition safe: INSERT IGNORE + DB UNIQUE constraint
  - status is always 'present' (never 'late' from NFC scans currently)

Return structure:
  {
    "success": bool,
    "message": str,
    "student_name": str | None,
    "student_photo": str | None,
    "duplicate": bool  (optional, only when duplicate)
  }

Side effects:
  - May write one row to attendance_records
  - Calls db.commit() on success
  - Always closes cursor and db
```

---

## 3. `apiFetch(path, options)` CONTRACT

```
Pre-conditions:
  - path: string starting with '/'
  - Server running at localhost:5000 (same origin)
  - TOKEN global is either a valid JWT string or null

Post-conditions:
  - Returns parsed JSON object on HTTP 2xx response
  - Throws Error(data.message) on HTTP 4xx/5xx response
  - Throws Error('Server error (Check console)') on non-JSON response

Invariants:
  - Always injects Authorization: Bearer <TOKEN> when TOKEN is set
  - Always injects Content-Type: application/json (unless FormData body)
  - Never mutates the TOKEN global
  - Never handles HTTP 401 specially (caller must handle re-login)

Side effects:
  - Logs to console.error on failure
  - Makes one HTTP fetch request per call
```

---

## 4. ROUTE HANDLER CONTRACT

```
All @jwt_required() route handlers must:

Pre-conditions:
  - Valid JWT in Authorization header
  - JWT must not be expired (24h TTL)
  - JWT must contain {role, name, account_type} claims

Post-conditions:
  - Always return jsonify() response
  - Always include HTTP status code
  - 200: Success with data
  - 400: Bad request (missing/invalid input)
  - 401: Unauthorized (handled by JWT middleware, not route)
  - 403: Forbidden (wrong role)
  - 404: Resource not found
  - 409: Conflict (e.g., duplicate NFC scan)
  - 500: Internal server error

Invariants:
  - MUST use try/finally for all get_db() calls
  - MUST NOT expose raw Python exception messages to client in production
  - MUST validate role before performing write operations
  - Response JSON structure must remain backward compatible

Error response format:
  {"success": false, "message": "Human readable error in Arabic or English"}
```

---

## 5. ATTENDANCE WRITE CONTRACT

```
For NFC attendance (attendance_records):
  - Write: INSERT IGNORE INTO attendance_records
  - Uniqueness: UNIQUE(student_id, session_id)
  - Atomicity: single INSERT, committed immediately

For manual attendance (attendance):
  - Write: INSERT ... ON DUPLICATE KEY UPDATE
  - Uniqueness: UNIQUE(student_id, subject_name, week_number, doctor_id)
  - Atomicity: single INSERT/UPDATE, committed immediately
  - Valid status values: 'present', 'absent', 'cancelled'
  - Valid week range: 1–14 inclusive

Both systems are INDEPENDENT. Writing to one does NOT affect the other.
```

---

## 6. SESSION LIFECYCLE CONTRACT

```
State machine:
  [created] → status='active' → status='completed'

  START: POST /dashboard/sessions/start
    Pre: No active session for this doctor today
    Post: New session created with status='active'
    Idempotent: Returns existing session_id if already active

  END: POST /dashboard/sessions/end
    Pre: Active session exists for this doctor today
    Post: Session status='completed', end_time=NOW()
    Side effect: check_consecutive_absence() called for all students

  AUTO-CLOSE: GET /dashboard/current-session
    If session open > 8 hours → automatically set to 'completed'
    (Side effect in GET endpoint — architectural issue, not a bug to fix now)

  NFC SCAN GUARD:
    record_attendance() rejects if session.status != 'active'
```

---

## 7. AUTHENTICATION CONTRACT

```
Login flow:
  Input: {email, password, role}
  
  Step 1: Find account
    - role='doctor'/'admin' → query users table
    - role='student'        → query students table
    - role absent           → query users, then students
  
  Step 2: Verify
    - werkzeug.check_password_hash(stored_hash, input_password)
  
  Step 3: Role check
    - If role specified AND actual_role != role → 403
  
  Step 4: Issue JWT
    identity = str(user_id)
    claims = {role, name, account_type: 'user'|'student'}
    TTL = 24 hours

Token structure (decoded):
  {
    "sub": "42",              // user/student ID as string
    "role": "doctor",         // or "student" or "admin"
    "name": "Dr. Ahmed",
    "account_type": "user",   // or "student"
    "exp": <timestamp>,
    "iat": <timestamp>
  }

Logout:
  Client-side only: clear localStorage
  Server has no token blacklist
```

---

## 8. EXPORT CONTRACT

```
All export endpoints:
  Auth: doctor or admin role required
  Output: file download via send_file()
  File generation: entirely in memory (BytesIO, no disk writes)
  
  On success:
    Content-Type: application/vnd.openxmlformats...
    Content-Disposition: attachment; filename="..."
    HTTP 200
  
  On failure:
    HTTP 400 (missing parameters) or HTTP 403 (wrong role) or HTTP 404 (no data)
    JSON body: {"success": false, "message": "..."}
  
  Naming convention:
    Excel: [Subject]_[Type]_[Date].xlsx
    Word:  [Type]_[Date].docx
```

---

## 9. AI ENGINE CONTRACT

```
generate_insights(students: list) -> list:

Input:
  students: list of dicts with keys:
    - name: str
    - total_sessions: int (0 entries are skipped)
    - absences: int
    - lates: int

Output:
  Sorted list (descending risk) of:
    - student: str
    - risk: int (0–100)
    - level: "critical" (>=85) | "warning" (>=60)
    - message: str (in Arabic)

Guarantees:
  - Students with total_sessions=0 are excluded
  - Only students with risk >= 60 are included
  - Output sorted by risk descending
  - Pure function: no DB access, no side effects
  - Deterministic: same input → same output always
```

# SYSTEM_INVARIANTS.md
# Mushref-System-11 — System Invariants

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Definition**: An invariant is a condition that MUST ALWAYS be true regardless of what code is added, modified, or removed. Violating any invariant will break the system.

---

## INVARIANT REGISTRY

### INV-001: NFC Attendance Idempotency
**Condition**: Scanning the same NFC card multiple times during the same session must produce exactly one attendance record.
**Protected by**:
- `INSERT IGNORE` in `attendance.py:record_attendance()`
- `UNIQUE KEY unique_student_session (student_id, session_id)` in `attendance_records` table
**Violation consequence**: Duplicate attendance records; inflated attendance counts.
**Files**: `attendance.py`, `schema.sql`

---

### INV-002: Manual Attendance Idempotency
**Condition**: Saving attendance for the same student/subject/week/doctor combination multiple times must result in exactly one row (the latest state).
**Protected by**:
- `INSERT INTO attendance ... ON DUPLICATE KEY UPDATE status=VALUES(status)` pattern
- `UNIQUE KEY unique_student_subject_week_doctor (student_id, subject_name, week_number, doctor_id)`
**Violation consequence**: Duplicate weekly attendance records; incorrect report calculations.
**Files**: `dashboard.py:save_attendance()`, `schema.sql`

---

### INV-003: JWT Claims Structure
**Condition**: Every JWT issued by the login system must contain `{role, name, account_type}` in `additional_claims`.
**Used by**:
- `get_jwt()['role']` → checked in every protected route
- `get_jwt()['account_type']` → determines which DB table to query for student-specific endpoints
**Violation consequence**: Route permission checks fail; student endpoints become inaccessible.
**Files**: `auth.py:login()`, all routes using `get_jwt()`

---

### INV-004: Dual-Table Authentication
**Condition**: The login system must support authentication for accounts in BOTH `users` table (doctors/admins) AND `students` table. This is a design requirement, not a bug.
**Protected by**: `auth.py:login()` two-step query logic.
**Violation consequence**: Either doctors or students cannot log in.
**Files**: `auth.py`, `password_reset.py:find_account_by_email()`

---

### INV-005: `apiFetch()` Authorization Header
**Condition**: All API calls from the frontend must include `Authorization: Bearer <TOKEN>` when a token is available.
**Protected by**: `apiFetch()` function in `app.js`
**Violation consequence**: All `@jwt_required()` routes return 401.
**Files**: `app.js:apiFetch()`

---

### INV-006: `localStorage` Key Names
**Condition**: The following localStorage keys must never be renamed:
- `mushref_token` — authentication token
- `mushref_user` — cached user info
- `mushref_lang` — language preference
- `mushref_theme` — theme preference
**Violation consequence**: Session state is lost on page reload; users cannot stay logged in.
**Files**: `app.js` (multiple locations)

---

### INV-007: `try/finally` Database Connection Teardown
**Condition**: Every code path that calls `get_db()` must call `cursor.close()` and `db.close()` in a `finally` block.
**Protected by**: Code review and this documentation.
**Violation consequence**: MySQL connection pool exhaustion under sustained load.
**Files**: All route files, `attendance.py`

---

### INV-008: `schema.sql` Is Reference-Only in Production
**Condition**: `schema.sql` must never be executed on a live production database.
**Protected by**: Explicit developer knowledge and deployment procedures.
**Violation consequence**: Complete data loss (all tables dropped and recreated empty).
**Files**: `database/schema.sql`, `database/migrate_db.py`

---

### INV-009: DOM ID Stability
**Condition**: HTML element IDs referenced by `app.js` (via `getElementById`, `querySelector`) must not be renamed or removed without corresponding `app.js` updates.
**Protected by**: This documentation and careful cross-file review.
**Violation consequence**: Silent JavaScript null reference errors; broken UI interactions.
**Files**: `index.html` ↔ `app.js`

---

### INV-010: API Endpoint URL Stability
**Condition**: All existing API endpoint URLs (path strings in Blueprint routes) must remain unchanged.
**Protected by**: This documentation.
**Violation consequence**: Frontend `apiFetch()` calls return 404; affected features break.
**Files**: All `routes/*.py` files ↔ `app.js` call sites

---

### INV-011: Attendance Write Atomicity
**Condition**: Writing an attendance record must be atomic — either fully committed or fully rolled back on error.
**Protected by**: `db.commit()` after successful insert, `db.rollback()` in exception handlers.
**Violation consequence**: Partial attendance writes; inconsistent data.
**Files**: `attendance.py`, `dashboard.py:save_attendance()`

---

### INV-012: Week Number Constraint (1–14)
**Condition**: All attendance week numbers must be between 1 and 14 inclusive.
**Protected by**:
- DB CHECK constraint: `week_number TINYINT NOT NULL CHECK (week_number BETWEEN 1 AND 14)`
- Application-level: `week_number = max(1, min(14, int(week_number)))` in `start_session()`
**Violation consequence**: Data inconsistency; out-of-range weeks ignored by reporting logic.
**Files**: `schema.sql`, `dashboard.py`

---

### INV-013: Attendance Status Values
**Condition**: All attendance status values must be one of the defined ENUM values.
- `attendance_records.status`: `'present'` | `'late'`
- `attendance.status`: `'present'` | `'absent'` | `'cancelled'`
**Protected by**: MySQL ENUM type enforcement.
**Violation consequence**: MySQL rejects inserts; frontend rendering relies on exact string matching.
**Files**: `schema.sql`, `dashboard.py`, `export.py`, `app.js`

---

### INV-014: Session Status Values
**Condition**: `sessions.status` must only be `'active'` or `'completed'`.
**Protected by**: MySQL ENUM type.
**Violation consequence**: NFC scan rejects as "session not active"; auto-close logic misbehaves.
**Files**: `schema.sql`, `attendance.py`, `dashboard.py`

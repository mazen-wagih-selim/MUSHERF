# DEVELOPER_WARNINGS.md
# Mushref-System-11 — Developer Warnings

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Audience**: All developers (human and AI) modifying this codebase.
> **Priority**: Read this BEFORE touching any code.

---

## ⛔ RULE ZERO: DO NOT RUN `schema.sql` OR `migrate_db.py` IN PRODUCTION

Both files **DROP ALL TABLES** before recreating them. Running either on a production database will **permanently delete all student, attendance, grade, and session data** with no recovery path.

---

## 🔴 CRITICAL WARNINGS

### W-001: `get_db()` MUST Always Use `try/finally`

**Every** route that calls `get_db()` must close the cursor and connection in a `finally` block, even if an exception is raised.

```python
# ✅ CORRECT:
db = get_db()
cursor = db.cursor(dictionary=True)
try:
    cursor.execute("SELECT ...")
    result = cursor.fetchall()
    return jsonify(result)
except Exception as e:
    db.rollback()
    return jsonify({"error": str(e)}), 500
finally:
    cursor.close()   # ALWAYS
    db.close()       # ALWAYS

# ❌ WRONG (connection leaks on exception):
db = get_db()
cursor = db.cursor()
cursor.execute("SELECT ...")
result = cursor.fetchall()
cursor.close()
db.close()
return jsonify(result)
```

**Consequence of violation**: MySQL connection exhaustion under load. Each `get_db()` call opens a new TCP connection. There is no connection pool.

---

### W-002: NEVER Modify `attendance_records` UNIQUE Constraint

```sql
UNIQUE KEY unique_student_session (student_id, session_id)
```

This constraint, combined with `INSERT IGNORE`, is the NFC idempotency guarantee. A student's card can be scanned 100 times in one second — only one record will be written. Removing this enables duplicate attendance records.

---

### W-003: NEVER Modify `attendance` Table UNIQUE Constraint

```sql
UNIQUE KEY unique_student_subject_week_doctor (student_id, subject_name, week_number, doctor_id)
```

This protects the manual weekly attendance from duplicates. The `INSERT ... ON DUPLICATE KEY UPDATE` pattern relies on this constraint.

---

### W-004: `dashboard.py` Has a Quadruple Function Definition Bug

**Location**: Lines 967–1125 of `dashboard.py`

The route function `get_student_attendance()` is defined 4 times in sequence. Only the **last definition** (line 1073) is active. The last definition contains a **schema error** — it queries `students WHERE user_id=%s` which is an invalid column.

**Impact**: `GET /dashboard/student/attendance` returns HTTP 500 for all students.

**Safe fix**: Delete definitions at lines 967–1037 (the first three duplicates). Keep only the first one which has correct logic (lines 967–1002). Alternatively, keep definitions starting at line 967 and remove the others.

---

### W-005: JWT Secrets MUST Be Overridden in Production

Default values in `config.py`:
```python
SECRET_KEY = 'dev-secret-key-change-in-production'
JWT_SECRET_KEY = 'jwt-dev-secret-change-in-production'
```

With these default keys, any attacker can forge JWT tokens and impersonate any user, including admins. Set via environment variables in production:
```
SECRET_KEY=<random-256-bit-key>
JWT_SECRET_KEY=<different-random-256-bit-key>
```

---

### W-006: DOM ID Renames Break JavaScript Silently

`app.js` uses `document.getElementById('element-id')` and `document.querySelector('.class-name')` extensively. HTML element IDs are not type-checked. Renaming an ID in `index.html` without updating `app.js` causes silent `null` reference errors that only appear at runtime.

**Before renaming any DOM ID**:
1. Search `app.js` for the current ID string.
2. Update all references.
3. Test in browser DevTools console.

---

### W-007: `apiFetch()` Must Not Be Modified

The `apiFetch()` function in `app.js` is called ~40+ times throughout the frontend. Any change to its signature, behavior, or error-throwing logic will break the entire application.

**Allowed**: Adding default options or logging inside the function body.
**Not allowed**: Changing the function signature, removing the Authorization header injection, or changing error throw behavior.

---

### W-008: The `attendance` and `attendance_records` Tables Are NOT Synchronized

These are two independent attendance systems:
- `attendance_records` = NFC scanner auto-log (immutable).
- `attendance` = Manual weekly attendance (editable by doctor).

Dashboard KPIs use `attendance` (manual) for weekly stats and `attendance_records` (NFC) for live/today stats. Adding logic that assumes they are synchronized will produce incorrect data.

---

### W-009: `schedule` Table May Not Exist

The `get_schedule()` route silently catches exceptions and returns `{}` if the `schedule` table is missing or empty. Any code that depends on schedule data must handle `{}` responses gracefully.

---

### W-010: `subject_name` Is a String FK, Not a Proper Foreign Key

The `subject_name` VARCHAR column is used as a join key between `sessions`, `attendance`, `grade_components`, and `subjects` tables. There is no proper FK constraint enforcing referential integrity on `subject_name`.

**Consequence**: Renaming a subject in `subjects` does NOT cascade to `sessions`, `attendance`, or `grade_components`. Data becomes orphaned. Always update all tables atomically if renaming subjects.

---

## 🟠 HIGH-PRIORITY WARNINGS

### W-011: No Server-Side JWT Invalidation

Logout only clears `localStorage`. The JWT token remains cryptographically valid until its 24-hour TTL expires. There is no token blacklist or revocation mechanism.

**Implication**: If a token is compromised, it cannot be invalidated server-side within the 24-hour window.

---

### W-012: Email Notifications Use Synchronous SMTP

The `send_notifications()` route calls `smtplib.SMTP()` synchronously. For large student lists, this blocks the Flask worker thread for potentially several seconds per student email. Under load, this can cause request timeouts.

---

### W-013: `get_ai_insights()` Has N+1 Query Problem

For each student, it runs 4 correlated subqueries. For 100 students, this generates ~400 SQL queries in one request. This will be slow on large datasets.

---

### W-014: `get_current_session()` Modifies State (GET Endpoint)

`GET /dashboard/current-session` auto-closes sessions open longer than 8 hours by running an `UPDATE sessions SET status='completed'`. This is a side effect in a GET request — it violates HTTP idempotency.

---

### W-015: Student Photo Uploads Have No File Type Validation

In `upload_student_photo()`, only `secure_filename()` is applied. There is no MIME type or extension validation. A malicious user could upload non-image files.

**Recommended addition** (safe, additive):
```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
if ext not in ALLOWED_EXTENSIONS:
    return jsonify({"error": "Invalid file type"}), 400
```

---

## 🟡 MEDIUM-PRIORITY WARNINGS

### W-016: No Input Length Validation on Bulk Operations

`save_grades_batch()` accepts unbounded `grades` arrays. A client could submit thousands of grade entries in one request, causing performance issues.

### W-017: `password_resets` Table Is Never Cleaned Up

Expired and used OTP records accumulate in `password_resets` indefinitely. Add a periodic cleanup job or scheduled SQL:
```sql
DELETE FROM password_resets WHERE expires_at < DATE_SUB(NOW(), INTERVAL 1 DAY);
```

### W-018: Simulation Mode Logs OTPs to Console

When SMTP/Twilio is not configured, OTPs are printed to the server console. This is fine in development but is a security risk if logs are shipped to a centralized logging service in production.

### W-019: Chart.js Canvas Dimensions Issue

Charts fail to render correctly if their parent `<div>` is hidden (`display: none`) when `new Chart()` is called. Canvas elements have 0 width/height when hidden. Always initialize charts AFTER making the parent div visible.

### W-020: `delete_student_api()` Does Not Cascade Attendance Table

```python
cursor.execute("DELETE FROM attendance_records WHERE student_id=%s", (sid,))
cursor.execute("DELETE FROM students WHERE id=%s", (sid,))
```

This manually deletes `attendance_records` before deleting the student. However, the DB schema has `ON DELETE CASCADE` on `attendance_records.student_id`. The manual delete is redundant but harmless. More importantly, `attendance`, `student_grades`, and `password_resets` records are handled by DB CASCADE — this is correct.

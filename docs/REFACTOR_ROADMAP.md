# REFACTOR_ROADMAP.md
# Mushref-System-11 — Safe Refactor Roadmap

> **Generated**: 2026-04-28 | **AI Agent Phase**: 4 of 4
> **Purpose**: Prioritized, phased plan for future safe modularization.
> **Principle**: Every step must be independently reversible. No step should break production.

---

## PHASE OVERVIEW

| Phase | Name | Risk | Estimated Effort | Status |
|---|---|---|---|---|
| P1 | Fix Production Bugs | 🔴 URGENT | 1 hour | ⏳ Pending |
| P2 | Performance Hardening | 🟠 MEDIUM | 2–3 days | ⏳ Pending |
| P3 | Backend Modularization | 🟡 MEDIUM | 1–2 weeks | ⏳ Future |
| P4 | Frontend Modularization | 🟡 MEDIUM | 1–2 weeks | ⏳ Future |
| P5 | Connection Pooling | 🟡 MEDIUM | 2–3 days | ⏳ Future |
| P6 | Test Suite Foundation | 🟢 LOW | 1 week | ⏳ Future |

---

## P1 — FIX PRODUCTION BUGS (DO FIRST)

### P1.1: Fix Quadruple Function Definition Bug [CRITICAL]

**File**: `backend/routes/dashboard.py`
**Problem**: `get_student_attendance()` defined 4 times (lines 967–1125). Only the last is active, and it has a schema error.
**Fix**:
1. Delete definitions at lines 1003–1125 (the 3 duplicate definitions).
2. Keep only the first definition (lines 967–1002).
3. Verify it does NOT reference `users` table or `user_id` column.

**Safe definition to keep**:
```python
@dashboard_bp.route("/student/attendance", methods=["GET"])
@jwt_required()
def get_student_attendance():
    student_id = get_jwt_identity()
    subject = request.args.get("subject")
    if not subject:
        return jsonify({"success": False, "message": "subject مطلوب"}), 400
    db = get_db()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT s.week_number, s.status AS session_status,
                   COALESCE(ar.status, 'absent') AS attendance_status
            FROM sessions s
            LEFT JOIN attendance_records ar
                ON ar.session_id = s.id AND ar.student_id = %s
            WHERE s.subject_name = %s
            ORDER BY s.week_number
        """, (student_id, subject))
        rows = cursor.fetchall()
        records = {}
        for row in rows:
            w = row["week_number"]
            if row["session_status"] == "cancelled":
                status = "cancelled"
            elif row["attendance_status"] == "present":
                status = "present"
            else:
                status = "absent"
            records[w] = {"status": status}
        return jsonify({"success": True, "records": records})
    finally:
        cursor.close()
        db.close()
```

**Rollback**: Revert via git if anything breaks.
**Invariants preserved**: Route URL unchanged, response format unchanged, DB access pattern unchanged.

---

### P1.2: Add File Type Validation to Photo Upload [MEDIUM]

**File**: `backend/routes/dashboard.py`
**Function**: `upload_student_photo()` and `update_me()`

Add after `photo = request.files.get("photo")`:
```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
ext = photo.filename.rsplit('.', 1)[-1].lower() if '.' in photo.filename else ''
if ext not in ALLOWED_EXTENSIONS:
    return jsonify({"success": False, "message": "نوع الملف غير مدعوم"}), 400
```

---

## P2 — PERFORMANCE HARDENING

### P2.1: Add Database Indexes

**Risk**: 🟢 VERY LOW — Index additions never break functionality.
**SQL to run** (via a new migration script):

```sql
-- File: backend/scripts/migrate_2026_04_28_add_performance_indexes.sql

-- Speed up attendance queries by doctor+subject
CREATE INDEX IF NOT EXISTS idx_attendance_doctor_subject 
    ON attendance(doctor_id, subject_name);

-- Speed up session queries by doctor+date
CREATE INDEX IF NOT EXISTS idx_sessions_doctor_date 
    ON sessions(doctor_id, start_time);

-- Speed up NFC records by student
CREATE INDEX IF NOT EXISTS idx_attendance_records_student 
    ON attendance_records(student_id);

-- Speed up weekly attendance lookups
CREATE INDEX IF NOT EXISTS idx_attendance_student_week 
    ON attendance(student_id, week_number);
```

---

### P2.2: Add Pagination to Student List

**File**: `backend/routes/dashboard.py`
**Function**: `get_students()`
**Approach**: Add optional `page` and `limit` query parameters with backward-compatible defaults.

```python
# Add pagination (backward compatible — defaults return all like before):
limit = request.args.get('limit', type=int, default=9999)  # default: all
offset = request.args.get('offset', type=int, default=0)
# Add "LIMIT %s OFFSET %s" to existing query with (limit, offset) params
# Add "total_count" to response for frontend pagination UI
```

---

### P2.3: Add DB Connection Pool Wrapper

**File**: Create `backend/models/db_pool.py`
**Approach**: Use `mysql.connector.pooling.MySQLConnectionPool`.
**Safety**: New module only. Existing `get_db()` in `attendance.py` remains unchanged.

```python
# db_pool.py — Optional pooled connection alternative
from mysql.connector import pooling

_pool = None

def get_pool():
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name="mushref_pool",
            pool_size=5,  # Conservative: 5 connections
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", ""),
            database=os.environ.get("DB_NAME", "mushref_db"),
            charset="utf8mb4"
        )
    return _pool

def get_db_pooled():
    """Pooled alternative to get_db(). Drop-in replacement."""
    return get_pool().get_connection()
```

New routes can opt into this. Existing routes keep using `get_db()`.

---

## P3 — BACKEND MODULARIZATION

### P3.1: Extract `check_consecutive_absence()` as Shared Utility

**Why**: Used in `dashboard.py` (internally) and duplicated in `export.py`.
**Action**:
1. Move `check_consecutive_absence()` to `models/attendance_utils.py`.
2. Import in both `dashboard.py` and `export.py`.
3. Remove the duplicated version from `export.py`.

**Risk**: 🟢 LOW — Function is pure (takes explicit args, opens its own DB connection).

---

### P3.2: Extract Doctor Stats Routes

**See**: `backend/routes/MODULE_BOUNDARIES.py` for function list.
**Process**:
1. Create `backend/routes/doctor_stats.py` with new Blueprint `doctor_stats_bp`.
2. Move functions from `dashboard.py` one at a time.
3. In `dashboard.py`, add re-exports for backward compatibility.
4. Register new Blueprint in `app.py` at same URL prefix `/dashboard`.
5. Verify each moved endpoint still responds correctly before moving the next.

---

## P4 — FRONTEND MODULARIZATION

### P4.1: Extract `apiFetch()` and Constants [FIRST STEP]

**Why**: This function is the foundation of all frontend API calls.
**Action**:
```html
<!-- In index.html, change: -->
<script src="/static/app.js"></script>

<!-- To (when ready): -->
<script type="module" src="/static/app.js"></script>
```

**CAUTION**: Switching to `type="module"` changes JavaScript scoping rules. All global functions referenced in `onclick="fn()"` HTML attributes must be explicitly attached to `window.*`. This is a significant change — plan carefully.

**Alternative (safer)**: Keep non-module script tag; extract logical sections using IIFE patterns or namespace objects.

---

## P5 — OBSERVABILITY & LOGGING

### P5.1: Standardize Logging Format

Currently inconsistent across routes:
```python
# Some routes use:
logger.error(f"[SESSION START ERROR] {e}")
# Others use:
print(f"Error: {e}")
```

Add structured logging to all routes:
```python
# Standard format:
logger.error(f"[{MODULE}.{FUNCTION}] {e}", extra={"endpoint": request.path, "user": user_id})
```

---

## P6 — TEST SUITE

### P6.1: Backend Unit Tests

**Framework**: `pytest` + `pytest-flask`
**First tests to write** (highest value):
1. `test_record_attendance_idempotency()` — scan same UID twice → one record
2. `test_login_doctor()` and `test_login_student()`
3. `test_save_attendance_upsert()` — save same week twice → one row
4. `test_get_student_attendance()` — fix for BUG-001

---

## MIGRATION SCRIPT TEMPLATE

```python
"""
Migration: YYYY-MM-DD — Description
Run: python backend/scripts/migrate_YYYY_MM_DD_description.py
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.attendance import get_db

def run_migration():
    db = get_db()
    cursor = db.cursor()
    try:
        # Migration SQL here
        cursor.execute("ALTER TABLE students ADD COLUMN phone VARCHAR(20) DEFAULT NULL")
        db.commit()
        print("✅ Migration successful")
    except Exception as e:
        db.rollback()
        print(f"❌ Migration failed: {e}")
    finally:
        cursor.close()
        db.close()

if __name__ == "__main__":
    run_migration()
```

---

## DEVELOPMENT WORKFLOW AMENDMENT

After generating this documentation suite, the recommended workflow for all future changes is:

```
1. Read QUICK_CONTEXT.md (system orientation)
2. Read SYSTEM_INVARIANTS.md (what must not change)
3. Read AI_SAFE_RULES.md (how to make changes safely)
4. Read RISK_ANALYSIS.md for the target files
5. Check DEVELOPER_WARNINGS.md for specific gotchas
6. Make change (additive preferred)
7. Verify with: python app.py → no startup error
8. Test endpoint manually or via browser
9. Update this REFACTOR_ROADMAP.md if completing a phase item
```

# RISK_ANALYSIS.md
# Mushref-System-11 — Risk Analysis Report

> **Generated**: 2026-04-28 | **AI Agent Phase**: 1 of 4
> **Purpose**: Pre-modification risk classification for every system component.
> **Risk Levels**: 🔴 CRITICAL | 🟠 HIGH | 🟡 MEDIUM | 🟢 LOW

---

## 1. FILE-LEVEL RISK REGISTRY

| File | Risk Level | Reason | Safe to Modify? |
|---|---|---|---|
| `backend/app.py` | 🔴 CRITICAL | System entry point; blueprint registration | Only additive changes |
| `backend/config.py` | 🔴 CRITICAL | JWT/DB secrets; changing breaks auth system-wide | Only add new keys |
| `backend/models/attendance.py` | 🔴 CRITICAL | `get_db()` used by ALL routes; `record_attendance()` is NFC core | Extreme caution |
| `backend/routes/dashboard.py` | 🔴 CRITICAL | 2258-line god object; all major APIs here | Additive only |
| `backend/routes/auth.py` | 🔴 CRITICAL | Login gateway; JWT structure shared across all routes | No structural changes |
| `backend/database/schema.sql` | 🔴 CRITICAL | Destructive if executed; defines all table structures | Read-only reference |
| `frontend/static/app.js` | 🔴 CRITICAL | 3408-line god object; all frontend behavior | Additive only |
| `frontend/templates/index.html` | 🟠 HIGH | All DOM IDs referenced by app.js | No ID renames |
| `backend/routes/export.py` | 🟠 HIGH | Export logic; in-memory file generation | Additive only |
| `backend/routes/password_reset.py` | 🟠 HIGH | Password security flow | No structural changes |
| `frontend/static/style.css` | 🟡 MEDIUM | Pure styling; no logic coupling | CSS-only changes safe |
| `backend/routes/nfc.py` | 🟡 MEDIUM | Thin 27-line wrapper; delegates to attendance.py | Additive only |
| `backend/models/ai_engine.py` | 🟢 LOW | Self-contained math module; no DB access | Can modify weights/thresholds |
| `backend/database/migrate_db.py` | 🔴 CRITICAL | Drops ALL tables if executed | Never run on production |
| `backend/database/migrate_attendance.py` | 🟠 HIGH | Alters attendance table structure | Incremental migrations only |

---

## 2. PRODUCTION BUGS IDENTIFIED

### BUG-001: Quadruple Function Definition (SEVERITY: CRITICAL)

**File**: `backend/routes/dashboard.py`
**Lines**: 967–1125

**Description**: `get_student_attendance()` is defined 4 times. Flask registers only the last definition. The last (active) definition contains schema-invalid logic:
```python
# Line 1087 — DEAD SCHEMA REFERENCE:
cursor.execute("SELECT id FROM students WHERE user_id=%s", (user_id,))
```
The `students` table does NOT have a `user_id` column. This will cause a `1054 Unknown column 'user_id'` MySQL error for every student attendance request.

**Severity**: 🔴 CRITICAL — `/dashboard/student/attendance` endpoint returns 500 for all requests.
**Fix Complexity**: LOW — Remove the 3 dead definitions; keep the first version (lines 967-1002).

---

### BUG-002: GET Endpoint Has Side Effect (SEVERITY: MEDIUM)

**File**: `backend/routes/dashboard.py`
**Function**: `get_current_session()` (line 1248)

**Description**: A GET endpoint (`/dashboard/current-session`) modifies database state if a session has been open for >8 hours (auto-closes it). This violates HTTP idempotency principles for GET methods.

**Severity**: 🟡 MEDIUM — Functional but architecturally incorrect. May cause issues with caching proxies.

---

### BUG-003: `export_current_session()` Missing try/finally (SEVERITY: LOW)

**File**: `backend/routes/export.py`
**Function**: `export_current_session()` (line 232)

**Description**: The function fetches a session then calls `export_attendance()`. If `export_attendance()` raises, the initial DB connections in `export_current_session` are never closed.

**Severity**: 🟢 LOW — Connection is eventually GC'd; but potential connection leak under load.

---

## 3. ATTENDANCE SYSTEM INTEGRITY RISKS

The attendance system has **two independent tracking mechanisms**. Confusion between them is the highest source of future bugs.

| Table | Mechanism | Who Writes | Idempotent? | Constraint |
|---|---|---|---|---|
| `attendance_records` | Automatic (NFC scan) | `nfc.py` → `attendance.py` | ✅ YES (`INSERT IGNORE` + UNIQUE) | `UNIQUE(student_id, session_id)` |
| `attendance` | Manual (Doctor UI) | `dashboard.py:save_attendance()` | ✅ YES (`INSERT ... ON DUPLICATE KEY UPDATE`) | `UNIQUE(student_id, subject_name, week_number, doctor_id)` |

**NEVER modify either UNIQUE constraint.** Both protect against data duplication and race conditions.

---

## 4. AUTHENTICATION RISK MATRIX

| Risk | Severity | Condition |
|---|---|---|
| JWT secret key not set in production | 🔴 CRITICAL | Default dev key used; any attacker can forge tokens |
| JWT `account_type` claim not validated in most routes | 🟠 HIGH | Routes read `role` from JWT claim without re-checking DB |
| Student can call doctor endpoints if they forge `role=doctor` claim | 🔴 CRITICAL | Only possible if JWT secret is compromised (above) |
| Password minimum length is 3 chars | 🟡 MEDIUM | `password_reset.py` line 554 |
| OTP delivery failure returns 500 | 🟡 MEDIUM | If SMTP/Twilio is configured but unreachable |
| `auth.py` falls through to searching both tables when `role` is absent | 🟡 MEDIUM | Potential cross-role login if same email exists in both tables |

---

## 5. DATABASE MODIFICATION RISK MATRIX

| Modification Type | Risk Level | Reason |
|---|---|---|
| Run `schema.sql` on existing DB | 🔴 CRITICAL | Drops ALL tables and recreates. All data is lost. |
| Add new column to `students` | 🟡 MEDIUM | Must also update all SELECT queries that depend on column set |
| Add new column to `attendance` | 🟡 MEDIUM | Export queries must be updated |
| Drop any FK constraint | 🔴 CRITICAL | Cascade behavior changes unpredictably |
| Rename `subject_name` column | 🔴 CRITICAL | Used as a join key across `sessions`, `attendance`, `grade_components`, `subjects` |
| Change `status` ENUM values | 🟠 HIGH | Frontend rendering logic uses exact string matching |
| Add index to `attendance_records` | 🟢 LOW | Safe; performance improvement only |
| Add new table | 🟢 LOW | No impact on existing queries |

---

## 6. FRONTEND MODIFICATION RISK MATRIX

| Modification Type | Risk Level | Reason |
|---|---|---|
| Rename any HTML element ID | 🔴 CRITICAL | `app.js` uses `getElementById()` extensively; fails silently |
| Change `apiFetch()` function signature | 🔴 CRITICAL | All ~40+ API calls in `app.js` depend on this function |
| Remove or change `localStorage` keys | 🔴 CRITICAL | Session state lost; users logged out unexpectedly |
| Change `t(ar, en)` function signature | 🟠 HIGH | All bilingual text in app will break |
| Modify NFC keyboard buffer logic | 🟠 HIGH | NFC scanning will stop working |
| Add new CSS class | 🟢 LOW | Purely additive |
| Modify chart initialization | 🟡 MEDIUM | Chart re-render logic sensitive to canvas element presence |

---

## 7. INVARIANTS THAT MUST NEVER CHANGE

> These are the absolute system invariants. Any modification that touches these is considered breaking.

```
INV-001: NFC attendance must be idempotent
  → Protected by: INSERT IGNORE + UNIQUE(student_id, session_id)

INV-002: Manual attendance must be idempotent  
  → Protected by: INSERT ... ON DUPLICATE KEY UPDATE + UNIQUE(student_id, subject_name, week_number, doctor_id)

INV-003: JWT token must carry {role, account_type, name} claims
  → Required by: dashboard.py (get_jwt() reads these) everywhere

INV-004: apiFetch() must inject Authorization Bearer header
  → Required by: Every @jwt_required() route

INV-005: localStorage keys mushref_token, mushref_user, mushref_lang, mushref_theme must persist
  → Required by: Page reload session restoration

INV-006: /auth/login must support both users and students tables
  → Required by: Dual-role system (Doctor + Student login)

INV-007: try/finally must always close DB cursor and connection
  → Required by: Preventing connection exhaustion

INV-008: schema.sql must only be executed via explicit migration scripts, never automatically
  → Required by: Data preservation
```

---

## 8. ROLLBACK STRATEGIES

| Change Type | Rollback Method |
|---|---|
| Adding a new Python file | Delete the file |
| Adding a new route | Remove the route function and URL registration |
| Modifying a route's logic | Revert via git diff or backup copy |
| Modifying DB schema | Run reverse migration SQL (`ALTER TABLE ... DROP COLUMN`) |
| Modifying `app.js` | Revert via git; note that app.js has no build step so changes are immediate |
| Modifying CSS | Revert via git; changes are immediate |
| Config changes | Revert `.env` file values |

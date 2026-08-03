# FILE_MAP.md
# Mushref-System-11 — Complete File Map

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Risk Levels**: 🔴 CRITICAL | 🟠 HIGH | 🟡 MEDIUM | 🟢 LOW

---

## BACKEND FILES

### `backend/app.py`
- **Type**: Core — Entry Point
- **Size**: 83 lines
- **Purpose**: Creates Flask app, registers Blueprints, serves static files and index.html, configures CORS and JWT.
- **Called by**: Python runtime / Gunicorn
- **Calls**: `config.py`, `routes/auth.py`, `routes/dashboard.py`, `routes/export.py`, `routes/nfc.py`, `routes/password_reset.py`
- **Risk**: 🔴 CRITICAL — Any import error here crashes the entire server.
- **Modification rules**: Only add new blueprints at end. Never remove CORS or JWT setup.

---

### `backend/config.py`
- **Type**: Core — Configuration
- **Size**: 121 lines
- **Purpose**: Defines `Config`, `DevelopmentConfig`, `ProductionConfig` classes. Controls JWT TTL, CORS, DB defaults, SMTP, and Twilio credentials.
- **Called by**: `app.py` (via `get_config()`), `dashboard.py` (inline import for EMAIL_*), `password_reset.py` (inline import for EMAIL_* and TWILIO_*)
- **Calls**: `os.environ`
- **Risk**: 🔴 CRITICAL — Changing JWT_ACCESS_TOKEN_EXPIRES invalidates all live tokens. Changing SECRET_KEY breaks Flask sessions. Changing JWT_SECRET_KEY makes all existing tokens invalid.
- **Key Assumption**: `get_db()` in `attendance.py` reads `os.environ` DIRECTLY — it does NOT use `Config` class values. Only migration scripts use `Config.MYSQL_*`.

---

### `backend/models/attendance.py`
- **Type**: Core — Database Factory + NFC Logic
- **Size**: 232 lines
- **Purpose**: Provides `get_db()` (connection factory used by all routes) and `record_attendance()` (NFC attendance write logic).
- **Called by**: ALL route files (`auth.py`, `dashboard.py`, `export.py`, `nfc.py`, `password_reset.py`)
- **Calls**: `mysql.connector`
- **Risk**: 🔴 CRITICAL — Most dangerous file in the system. A bug here breaks everything.
- **Critical methods**:
  - `get_db()` → Returns `mysql.connector.connection`. Must always be used with `try/finally`.
  - `record_attendance(nfc_uid, session_id)` → Core NFC logic. Protected by `INSERT IGNORE` and DB-level UNIQUE key. NEVER modify the idempotency logic.

---

### `backend/models/ai_engine.py`
- **Type**: Utility — AI Logic
- **Size**: 59 lines
- **Purpose**: Contains `AttendancePredictorNN` (single perceptron) and `generate_insights()`. Predicts student deprivation risk.
- **Called by**: `dashboard.py` (via `generate_insights()`)
- **Calls**: `math` (standard library only)
- **Risk**: 🟢 LOW — Self-contained. No DB access. Changing weights changes predictions only.
- **Key assumptions**: Weights are hardcoded. Students with 0 sessions are skipped.

---

### `backend/routes/auth.py`
- **Type**: Core — Authentication Routes
- **Size**: 186 lines
- **Purpose**: Single `POST /auth/login` endpoint. Searches `users` then `students` tables. Issues JWT with role/account_type claims.
- **Called by**: Frontend `apiFetch('/auth/login')`
- **Calls**: `get_db()`, `werkzeug.check_password_hash`, `flask_jwt_extended.create_access_token`
- **Risk**: 🔴 CRITICAL — JWT claim structure must remain stable. Any change to `additional_claims` keys must be reflected in all `get_jwt()` calls in dashboard.py.

---

### `backend/routes/dashboard.py`
- **Type**: Core — God Object Router
- **Size**: 2258 lines
- **Purpose**: All dashboard API endpoints for Doctor and Student views.
- **Called by**: Frontend via ~30 different apiFetch() paths
- **Calls**: `get_db()`, `generate_insights()`, `Config.EMAIL_*` (inline), `check_consecutive_absence()` (internal)
- **Risk**: 🔴 EXTREME — Any syntax error crashes all dashboard endpoints simultaneously.
- **Known bugs**: `get_student_attendance()` defined 4x (lines 967–1125). Only last definition active, and it contains a schema error.
- **Internal helpers**: `check_consecutive_absence()` (line 1717) — called by `end_session()`.

---

### `backend/routes/export.py`
- **Type**: Core — Export Routes
- **Size**: 742 lines
- **Purpose**: Generates Excel (openpyxl) and Word (python-docx) files in memory and streams them to browser.
- **Called by**: Frontend export buttons
- **Calls**: `get_db()`, `openpyxl`, `python-docx`, `io.BytesIO`
- **Risk**: 🟠 HIGH — Contains duplicate at-risk detection logic (same algorithm as `dashboard.py`). Divergence risk.
- **Note**: Style constants defined at module level (`_header_font`, `_present_fill`, etc.) — safe to modify.

---

### `backend/routes/nfc.py`
- **Type**: Thin Wrapper
- **Size**: 27 lines
- **Purpose**: Single `POST /nfc/scan` endpoint. Validates doctor/admin role. Delegates entirely to `record_attendance()`.
- **Called by**: Frontend NFC scan handler
- **Calls**: `record_attendance()` from `attendance.py`
- **Risk**: 🟡 MEDIUM — Thin wrapper. Core logic is in `attendance.py`.

---

### `backend/routes/password_reset.py`
- **Type**: Core — Password Reset OTP Flow
- **Size**: 644 lines
- **Purpose**: Implements 3-step OTP password reset (forgot → verify → reset). Supports Email/SMS/WhatsApp delivery. Supports both `users` and `students` tables.
- **Called by**: Frontend forgot-password flow
- **Calls**: `get_db()`, `Config.*` (inline), `smtplib`, `twilio`
- **Risk**: 🟠 HIGH — Security-sensitive. OTP hashed with SHA-256 before storage.
- **Simulation mode**: When SMTP/Twilio not configured, logs OTP to console/stdout.

---

### `backend/database/schema.sql`
- **Type**: Core — Database Schema Definition
- **Size**: 221 lines, 10 tables
- **Purpose**: Authoritative database structure definition. Used by `migrate_db.py` to recreate DB.
- **Called by**: `migrate_db.py` (execute)
- **Risk**: 🔴 CRITICAL — Contains `DROP TABLE IF EXISTS` for all tables at the top. Running this destroys all data.
- **Rule**: This file is a READ-ONLY REFERENCE in production. Never execute directly.

---

## FRONTEND FILES

### `frontend/templates/index.html`
- **Type**: Core — UI Container
- **Size**: 78KB
- **Purpose**: Single HTML file containing ALL page fragments. Every page (login, doctor dashboard, student dashboard, modals) is a hidden div. JS shows/hides them.
- **Called by**: Flask `app.py` (served at `GET /`)
- **Calls**: `app.js`, `style.css`, Chart.js (CDN), Font Awesome (CDN)
- **Risk**: 🟠 HIGH — All DOM element IDs referenced by `app.js`. Renaming any ID breaks functionality silently.

---

### `frontend/static/app.js`
- **Type**: Core — God Object JavaScript
- **Size**: 145KB (3408 lines)
- **Purpose**: All frontend logic. See FRONTEND_FLOW.md for complete breakdown.
- **Called by**: `index.html` via `<script src="/static/app.js">`
- **Calls**: `fetch()` (via `apiFetch()`), `document.*`, `localStorage.*`, `Chart.js`, Web Audio API
- **Risk**: 🔴 EXTREME — A syntax error in any part of this file breaks the entire frontend.
- **Critical globals**: `TOKEN`, `CURRENT_USER`, `currentRole`, `currentSessionId`, `nfcBuffer`

---

### `frontend/static/style.css`
- **Type**: Utility — Styling
- **Size**: 77KB
- **Purpose**: All visual styles. Includes dark/light theme variables, animation keyframes, layout grid.
- **Risk**: 🟡 MEDIUM — Pure CSS; no logic coupling. However, class names used by `app.js` for toggling (e.g., `.active`) must not be removed.
- **Critical classes**: `.active` (page visibility), `.light-theme` (theme toggle)

---

## DATABASE / MIGRATION FILES

### `backend/database/migrate_db.py`
- **Type**: Admin Script
- **Purpose**: Reads `schema.sql` and executes it against the DB. Recreates all tables from scratch.
- **Risk**: 🔴 CRITICAL — Destructive. Run only on empty/dev DB.
- **Rule**: NEVER run on production without backup.

### `backend/database/migrate_attendance.py`
- **Type**: Admin Script
- **Purpose**: Incremental migration for the `attendance` table (manual weekly tracking).
- **Risk**: 🟠 HIGH — Alters existing table structure.

### `backend/database/migrate_grades.py`
- **Type**: Admin Script
- **Purpose**: Creates `grade_components` and `student_grades` tables.
- **Risk**: 🟠 HIGH — Creates new tables; safe if run on existing DB.

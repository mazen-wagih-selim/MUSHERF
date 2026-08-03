# FAILURE_MODES.md
# Mushref-System-11 — Failure Mode Analysis

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Purpose**: Enumerate every known failure mode, its trigger, impact, and recovery path.

---

## FAILURE MODE REGISTRY

### FM-001: MySQL Connection Refused
**Trigger**: MySQL server not running, wrong credentials, wrong host/port.
**Impact**: ALL API endpoints return 500.
**Detection**: `[DATABASE ERROR] Failed to connect` in server logs.
**Recovery**:
1. Start MySQL: `net start mysql` (Windows) or `sudo systemctl start mysql` (Linux)
2. Verify credentials in `.env` file match database.
3. Run `python app.py` and check console for connection error.
**Files affected**: `attendance.py:get_db()` → all routes.

---

### FM-002: JWT Secret Mismatch
**Trigger**: `JWT_SECRET_KEY` changed while users have active tokens.
**Impact**: All users are logged out immediately. All API calls return 401 "Signature verification failed".
**Detection**: `401 Unauthorized` flood in logs.
**Recovery**: Roll back the JWT_SECRET_KEY to the previous value OR accept forced re-login for all users.
**Files affected**: `config.py`

---

### FM-003: `/dashboard/student/attendance` Returns 500
**Trigger**: This is an existing bug (BUG-001). The active route handler queries `students WHERE user_id=%s` — an invalid column.
**Impact**: Students cannot see their attendance records per subject.
**Detection**: HTTP 500 on GET `/dashboard/student/attendance`.
**Recovery**: Fix the quadruple function definition in `dashboard.py` lines 967–1125. Keep only the first definition.
**Files affected**: `dashboard.py` lines 1073–1125.

---

### FM-004: NFC Scanner Stops Registering
**Trigger**: `nfcReadingEnabled` is `false` (no active session) OR `currentSessionId` is `null`.
**Impact**: NFC cards are scanned physically but nothing happens in the app.
**Detection**: No toast notification appears when card is scanned.
**Recovery**: Doctor must start a session via `/dashboard/sessions/start`. Verify `currentSessionId` is set in browser devtools.
**Files affected**: `app.js` NFC buffer logic.

---

### FM-005: Charts Fail to Render
**Trigger**: JavaScript tries to initialize Chart.js before canvas element is visible in DOM.
**Impact**: Dashboard statistics page shows blank chart areas.
**Detection**: `Canvas is already in use` or `Cannot read properties of null` in browser DevTools console.
**Recovery**: Ensure chart initialization is called AFTER the page div has the `active` class applied. Destroy previous chart instances with `.destroy()` before recreating.
**Files affected**: `app.js` chart initialization functions.

---

### FM-006: Email Notifications Silently Fail
**Trigger**: SMTP is configured but the mail server rejects connection (firewall, bad credentials).
**Impact**: Doctor sees "تم إرسال الإشعار لـ 0 طالب". No students receive emails.
**Detection**: `[MAIL FAIL]` or `[MAIL ERROR]` entries in server logs.
**Recovery**: Check SMTP credentials in `.env`. Test connection manually. If not configured, system falls back to simulation mode (console logging).
**Files affected**: `dashboard.py:send_notifications()`

---

### FM-007: Export Files Fail to Download
**Trigger**: Memory error building large Excel/Word file, or incorrect response headers.
**Impact**: Browser shows "Network Error" or downloads a corrupt file.
**Detection**: HTTP 500 from export endpoint; `openpyxl` error in logs.
**Recovery**: Check for missing data (empty `students` list). Verify `BytesIO` is properly seeked to 0 before `send_file()`.
**Files affected**: `export.py`

---

### FM-008: Schedule Page Shows Empty
**Trigger**: `schedule` table is empty or was never populated.
**Impact**: Schedule page shows no data. Endpoint returns `{}`.
**Detection**: `{}` response from `/dashboard/schedule`; no error in logs.
**Recovery**: Run `scripts/migrate_real_schedule.py` to populate schedule data. This is expected behavior for new installations.
**Files affected**: `dashboard.py:get_schedule()`, `scripts/`

---

### FM-009: Frontend Shows Wrong Language After Language Switch
**Trigger**: Language is switched but only partial re-render occurs.
**Impact**: Mix of Arabic and English text on the same page.
**Detection**: Visual inspection.
**Recovery**: Trigger a full page re-render by calling the page's main load function after `setLanguage()`. Some text is rendered at component initialization and won't auto-switch.
**Files affected**: `app.js:setLanguage()`, all render functions using `t(ar, en)`

---

### FM-010: Photo Upload Fails
**Trigger**: `uploads/` directory doesn't exist, or write permission denied.
**Impact**: Student/doctor cannot update profile photo.
**Detection**: HTTP 500 from `/dashboard/student/me/photo`; `FileNotFoundError` in logs.
**Recovery**: `app.py` calls `os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)` on startup. If this fails, check file system permissions on the `frontend/static/uploads/` directory.
**Files affected**: `app.py`, `dashboard.py`

---

### FM-011: Session Already Active Error
**Trigger**: Doctor tries to start a new session when one is already active.
**Impact**: `start_session()` returns the existing session_id with `"يوجد جلسة مفتوحة بالفعل"`. This is intentional behavior, not a bug.
**Detection**: `success: true` but with the existing session_id.
**Recovery**: Doctor must end the current session first via `POST /dashboard/sessions/end`.
**Files affected**: `dashboard.py:start_session()`

---

### FM-012: Grade Save Silently Drops Entries
**Trigger**: `save_grades_batch()` receives component_ids that don't belong to the current doctor.
**Impact**: Grade entries for invalid components are silently dropped. No error returned.
**Detection**: Saved grade count is less than submitted count. No error in response.
**Recovery**: Verify component_ids match the doctor's current subject components from `GET /dashboard/grade-components`.
**Files affected**: `dashboard.py:save_grades_batch()`

---

### FM-013: App.js Syntax Error Breaks Entire Frontend
**Trigger**: Any JavaScript syntax error introduced into `app.js`.
**Impact**: The entire frontend stops working. All pages show blank content.
**Detection**: Browser console shows `SyntaxError` on `app.js` load.
**Recovery**: Fix the syntax error. Use `node --check app.js` to validate syntax before deploying.
**Files affected**: `app.js`

---

### FM-014: Flask Import Error on Startup
**Trigger**: Syntax error or import error in any route file or model file.
**Impact**: Flask app fails to start. All endpoints return 502/connection refused.
**Detection**: Python traceback on `python app.py`.
**Recovery**: Read the traceback to identify the error file. Fix the import or syntax issue.
**Files affected**: Any `routes/*.py` or `models/*.py` file.

---

### FM-015: `password_resets` OTP Locked After 5 Attempts
**Trigger**: User enters wrong OTP 5 times.
**Impact**: OTP record is marked `used=TRUE`. User cannot use the same OTP to reset.
**Detection**: API returns 429 "Max attempts exceeded".
**Recovery**: User must request a new OTP via `/auth/forgot-password`. The old record is invalidated.
**Files affected**: `password_reset.py:verify_otp()`

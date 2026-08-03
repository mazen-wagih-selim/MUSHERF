# DATABASE_INTELLIGENCE.md
# Mushref-System-11 — Database Intelligence Reference

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Database**: MySQL 8+ | `mushref_db` | Charset: `utf8mb4_unicode_ci`

---

## 1. TABLE INVENTORY

| # | Table | Rows Est. | Primary Use | Written By | Read By |
|---|---|---|---|---|---|
| 1 | `users` | Dozens | Doctor/Admin accounts | Seeds/Admin | auth.py, dashboard.py |
| 2 | `students` | Hundreds | Student accounts | dashboard.py | auth.py, all routes |
| 3 | `subjects` | ~5–20 | Course registry per doctor | Seeds/Admin | dashboard.py |
| 4 | `sessions` | Thousands | Lecture instances | dashboard.py | nfc.py, export.py |
| 5 | `attendance_records` | Tens of thousands | NFC auto-scan log | attendance.py | dashboard.py, export.py |
| 6 | `attendance` | Tens of thousands | Manual weekly attendance | dashboard.py | dashboard.py, export.py |
| 7 | `grade_components` | Dozens | Dynamic grade schema | dashboard.py | dashboard.py |
| 8 | `student_grades` | Thousands | Student scores | dashboard.py | dashboard.py |
| 9 | `schedule` | Hundreds | Weekly timetable | Scripts | dashboard.py |
| 10 | `password_resets` | Dynamic | OTP tokens | password_reset.py | password_reset.py |

---

## 2. SCHEMA DEEP DIVE

### Table: `users`
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
username     VARCHAR(100) NULL
full_name    VARCHAR(100) NOT NULL
email        VARCHAR(100) UNIQUE NOT NULL
password_hash VARCHAR(255) NOT NULL        -- werkzeug hash
role         ENUM('admin', 'doctor') NOT NULL DEFAULT 'doctor'
photo_url    VARCHAR(255) NULL
created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
```
**Key facts**:
- Doctors and Admins ONLY. Students are in separate `students` table.
- `username` is nullable — some doctors may not have one; login supports email OR username.
- `photo_url` stores relative path like `/static/uploads/filename.jpg`.

---

### Table: `students`
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
student_uid  VARCHAR(50) UNIQUE NULL        -- NFC card UID
full_name    VARCHAR(100) NOT NULL
email        VARCHAR(100) UNIQUE NOT NULL
password_hash VARCHAR(255) NOT NULL         -- werkzeug hash
level        VARCHAR(50) NULL               -- academic year/level
department   VARCHAR(50) NULL
photo_url    VARCHAR(255) NULL
created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
```
**Key facts**:
- `student_uid` is the NFC card identifier. Can be NULL if student has no NFC card.
- `UNIQUE(student_uid)` prevents duplicate NFC cards.
- No `user_id` FK — students are completely independent of `users` table.
- ⚠️ BUG in `dashboard.py` line 1087 assumes `WHERE user_id=%s` — this column does NOT exist.

---

### Table: `subjects`
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
subject_name VARCHAR(100) NOT NULL
level        VARCHAR(50) NULL
doctor_id    INT NOT NULL REFERENCES users(id) ON DELETE CASCADE
```
**Key facts**:
- Links courses to doctors.
- `subject_name` is used as a JOIN key across `sessions`, `attendance`, and `grade_components`.
- No `UNIQUE` on `(subject_name, doctor_id)` — a doctor could have duplicate subject names (design gap).

---

### Table: `sessions`
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
doctor_id    INT NOT NULL REFERENCES users(id)
subject_name VARCHAR(100) NOT NULL
week_number  INT DEFAULT 1                  -- Academic week 1–14
status       ENUM('active', 'completed') DEFAULT 'active'
start_time   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
end_time     TIMESTAMP NULL
```
**Key facts**:
- A doctor can have only ONE active session at a time (enforced in `start_session()` logic, NOT by DB constraint).
- `week_number` is set manually by the doctor when starting session (validated 1–14).
- Sessions never have status 'cancelled' — cancelled weeks use the `attendance` table with `status='cancelled'`.

---

### Table: `attendance_records` ⚠️ IMMUTABLE LOG
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
student_id   INT NOT NULL REFERENCES students(id) ON DELETE CASCADE
session_id   INT NOT NULL REFERENCES sessions(id) ON DELETE CASCADE
scanned_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
status       ENUM('present', 'late') DEFAULT 'present'

UNIQUE KEY unique_student_session (student_id, session_id)
```
**Key facts**:
- This is the NFC auto-attendance event log. Written by `record_attendance()`.
- The `UNIQUE(student_id, session_id)` is the primary idempotency guarantee. NEVER DROP THIS.
- `INSERT IGNORE` is used to handle race conditions safely.
- Once written, records are effectively immutable (no update endpoint exists).
- `status` is ALWAYS `'present'` from NFC scans. `'late'` is a future-use value.

---

### Table: `attendance` ⚠️ MUTABLE STATE
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
student_id   INT NOT NULL REFERENCES students(id) ON DELETE CASCADE
doctor_id    INT NOT NULL REFERENCES users(id) ON DELETE CASCADE
subject_name VARCHAR(100) NOT NULL
week_number  TINYINT NOT NULL CHECK (week_number BETWEEN 1 AND 14)
status       ENUM('present', 'absent', 'cancelled') NOT NULL DEFAULT 'absent'
note         TEXT NULL
created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
updated_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP

UNIQUE KEY unique_student_subject_week_doctor (student_id, subject_name, week_number, doctor_id)
```
**Key facts**:
- This is the MANUAL attendance system. Updated via the Doctor UI.
- The `UNIQUE(student_id, subject_name, week_number, doctor_id)` ensures one record per student per subject per week per doctor. NEVER DROP THIS.
- `INSERT ... ON DUPLICATE KEY UPDATE` is used for upsert operations.
- 'cancelled' status means the entire lecture was cancelled — not the student's absence.
- Used by: `get_weekly()`, `get_doctor_stats()`, `export_weekly_attendance()`, `check_consecutive_absence()`.

---

### Table: `grade_components`
```sql
id             INT AUTO_INCREMENT PRIMARY KEY
subject_name   VARCHAR(100) NOT NULL
doctor_id      INT NOT NULL REFERENCES users(id) ON DELETE CASCADE
component_name VARCHAR(100) NOT NULL
max_score      DECIMAL(5,2) NOT NULL
created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP

UNIQUE KEY unique_subject_component_doctor (subject_name, component_name, doctor_id)
```
**Key facts**:
- Allows doctors to define dynamic grade schemas (e.g., "Midterm: 30 pts", "Quiz: 10 pts").
- Replaces legacy static column approach.
- Cascade delete: dropping a component removes all student scores for it.

---

### Table: `student_grades`
```sql
id           INT AUTO_INCREMENT PRIMARY KEY
student_id   INT NOT NULL REFERENCES students(id) ON DELETE CASCADE
component_id INT NOT NULL REFERENCES grade_components(id) ON DELETE CASCADE
score        DECIMAL(5,2) NOT NULL
updated_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP

UNIQUE KEY unique_student_component (student_id, component_id)
```
**Key facts**:
- `INSERT ... ON DUPLICATE KEY UPDATE score = VALUES(score)` is used for batch saves.
- Cascade: deleting a student or grade_component removes their grades.

---

### Table: `schedule`
```sql
id               INT AUTO_INCREMENT PRIMARY KEY
doctor_id        INT NULL REFERENCES users(id) ON DELETE SET NULL
doctor_name_text VARCHAR(150) NULL
subject          VARCHAR(150) NOT NULL
group_name       VARCHAR(50) NULL
day_of_week      ENUM('saturday','sunday','monday','tuesday','wednesday','thursday','friday')
slot_number      TINYINT DEFAULT 1
start_time       TIME NULL
end_time         TIME NULL
hall             VARCHAR(100) NULL
```
**Key facts**:
- `doctor_id` is nullable (teaching assistants with no system account).
- `doctor_name_text` stores free-text name when doctor has no account.
- Populated via `scripts/migrate_real_schedule.py` or admin input.
- The dashboard `get_schedule()` catches exceptions and returns `{}` if table is empty or missing.

---

### Table: `password_resets`
```sql
id              INT AUTO_INCREMENT PRIMARY KEY
user_id         INT NULL REFERENCES users(id) ON DELETE CASCADE
student_id      INT NULL REFERENCES students(id) ON DELETE CASCADE
otp_hash        VARCHAR(255) NOT NULL            -- SHA-256 of OTP
delivery_method ENUM('email','sms','whatsapp') DEFAULT 'email'
expires_at      TIMESTAMP NOT NULL               -- 5 minutes from creation
attempts        INT DEFAULT 0                    -- Max 5 attempts
used            BOOLEAN DEFAULT FALSE
reset_token     VARCHAR(255) NULL               -- UUID, set after OTP verification
created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
```
**Key facts**:
- Either `user_id` OR `student_id` is set per row. Never both.
- OTP is stored as SHA-256 hash, never plain text.
- `reset_token` is a UUID issued after OTP verification; valid for OTP expiry + 10 minutes.
- Rate limited to 3 requests per account per 15 minutes.

---

## 3. CASCADE RELATIONSHIPS (DATA LOSS ZONES)

```
DELETE FROM users WHERE id=X:
  → CASCADE: subjects (doctor_id)
  → CASCADE: sessions (doctor_id)
  → CASCADE: attendance (doctor_id)
  → CASCADE: grade_components (doctor_id)
  → SET NULL: schedule (doctor_id)
  → CASCADE: password_resets (user_id)
  → [Via sessions CASCADE]: attendance_records

DELETE FROM students WHERE id=X:
  → CASCADE: attendance_records (student_id)
  → CASCADE: attendance (student_id)
  → CASCADE: student_grades (student_id)
  → CASCADE: password_resets (student_id)

DELETE FROM sessions WHERE id=X:
  → CASCADE: attendance_records (session_id)

DELETE FROM grade_components WHERE id=X:
  → CASCADE: student_grades (component_id)
```

---

## 4. QUERY-HEAVY TABLES & PERFORMANCE

| Table | Access Pattern | Optimization Status |
|---|---|---|
| `attendance_records` | JOINed with `sessions` and `students` on every dashboard load | ⚠️ No composite index on `(student_id, session_id)` beyond UNIQUE |
| `attendance` | Filtered by `(doctor_id, subject_name, week_number)` frequently | ⚠️ No covering index |
| `sessions` | Filtered by `doctor_id + DATE(start_time) + status` frequently | ⚠️ No index on `start_time` |
| `students` | Full table scans for reports | ⚠️ No pagination |

**Recommended indexes** (safe to add, no behavioral change):
```sql
CREATE INDEX idx_attendance_doctor_subject ON attendance(doctor_id, subject_name);
CREATE INDEX idx_attendance_records_student ON attendance_records(student_id);
CREATE INDEX idx_sessions_doctor_date ON sessions(doctor_id, start_time);
```

---

## 5. DANGEROUS MODIFICATION ZONES

| What to Never Change | Why |
|---|---|
| `UNIQUE KEY unique_student_session` in `attendance_records` | Removes NFC idempotency |
| `UNIQUE KEY unique_student_subject_week_doctor` in `attendance` | Allows duplicate manual attendance |
| `status ENUM` values in `attendance` | Frontend string-matches exactly: `'present'`, `'absent'`, `'cancelled'` |
| `status ENUM` values in `sessions` | Route logic checks `== 'active'` and `== 'completed'` |
| `subject_name` column naming | Used as JOIN key across 5 tables, not a proper FK |
| Any `CASCADE DELETE` behavior | Unexpected data loss on delete operations |

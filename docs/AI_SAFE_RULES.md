# AI_SAFE_RULES.md
# Mushref-System-11 — AI Safe Rules

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Audience**: Future AI agents (LLMs, autonomous coders) working on this codebase.
> **Purpose**: Rules an AI must follow to avoid breaking this production system.

---

## ABSOLUTE RULES (NEVER VIOLATE)

```
RULE-A1: Never modify the UNIQUE constraint on attendance_records(student_id, session_id)
RULE-A2: Never modify the UNIQUE constraint on attendance(student_id, subject_name, week_number, doctor_id)
RULE-A3: Never remove INSERT IGNORE from record_attendance() in attendance.py
RULE-A4: Never change the JWT claims structure {role, name, account_type} in auth.py
RULE-A5: Never rename DOM element IDs in index.html without updating all app.js references
RULE-A6: Never change the apiFetch() function signature or behavior
RULE-A7: Never change localStorage key names (mushref_token, mushref_user, mushref_lang, mushref_theme)
RULE-A8: Never run schema.sql or migrate_db.py on a populated database
RULE-A9: Never change ENUM values for attendance.status or sessions.status
RULE-A10: Never remove try/finally blocks that close DB cursors and connections
```

---

## SAFE MODIFICATION PATTERNS

### Pattern SM-01: Adding a New API Endpoint

```python
# ✅ SAFE — additive, no existing behavior changed:

@dashboard_bp.route("/new-endpoint", methods=["GET"])
@jwt_required()
def new_endpoint():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT ... FROM ... WHERE doctor_id = %s", (get_jwt_identity(),))
        result = cursor.fetchall()
        return jsonify({"success": True, "data": result})
    except Exception as e:
        logger.error(f"[NEW ENDPOINT ERROR] {e}")
        return jsonify({"success": False, "message": str(e)}), 500
    finally:
        cursor.close()   # ALWAYS
        db.close()       # ALWAYS
```

---

### Pattern SM-02: Adding a New Column to a Table

```python
# ✅ SAFE — incremental migration, no destructive DDL:

# File: backend/scripts/migrate_YYYY_MM_DD_add_column_name.py

db = get_db()
cursor = db.cursor()
try:
    cursor.execute("""
        ALTER TABLE students 
        ADD COLUMN phone VARCHAR(20) DEFAULT NULL
    """)
    db.commit()
    print("Migration successful")
except Exception as e:
    print(f"Migration error: {e}")
    db.rollback()
finally:
    cursor.close()
    db.close()

# ⚠️ Run once only. Add to DEVELOPMENT.md after running.
# ⚠️ Update schema.sql for reference (but don't re-run schema.sql).
```

---

### Pattern SM-03: Adding Frontend Functionality

```javascript
// ✅ SAFE — adding new function (does not modify existing functions):

// Add at end of app.js or in a logically grouped section
async function newFeatureFunction() {
  try {
    const data = await apiFetch('/dashboard/new-endpoint');
    // Update specific DOM element
    const container = document.getElementById('existing-container-id');
    if (!container) return; // Defensive null check
    container.innerHTML = data.items.map(item => `
      <div class="card">${item.name}</div>
    `).join('');
  } catch (e) {
    console.error('newFeatureFunction error:', e);
    showToast(t('حدث خطأ', 'An error occurred'), 'error');
  }
}
```

---

### Pattern SM-04: Fixing a Bug Without Changing Behavior

```python
# ✅ SAFE — fixing logic without changing API surface:

# Before fixing: verify the endpoint URL doesn't change
# Before fixing: verify the response structure doesn't change
# Before fixing: verify the DB tables touched don't change

# Document the fix with a comment:
# [FIX 2026-04-28] Fixed: was querying invalid column 'user_id' in students table
# Old code: cursor.execute("SELECT id FROM students WHERE user_id=%s", ...)
# New code:
cursor.execute("SELECT id FROM students WHERE id=%s", (student_id,))
```

---

### Pattern SM-05: Adding Defensive Checks

```python
# ✅ SAFE — additive validation that doesn't change success-path behavior:

@dashboard_bp.route("/students", methods=["POST"])
@jwt_required()
def add_student():
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    
    # ✅ ADD: Length validation (additive, doesn't change success behavior)
    if len(name) > 100:
        return jsonify({"success": False, "message": "الاسم طويل جداً"}), 400
    if len(email) > 100:
        return jsonify({"success": False, "message": "البريد الإلكتروني طويل جداً"}), 400
    
    # ... rest of existing logic unchanged
```

---

## ANTI-PATTERNS (NEVER DO THESE)

### Anti-Pattern AP-01: Changing Route URLs

```python
# ❌ NEVER do this:
@dashboard_bp.route("/weekly-data", methods=["GET"])  # was: /weekly
def get_weekly():
    ...

# Why: Frontend calls apiFetch('/dashboard/weekly')
# Result: All weekly chart requests fail with 404
```

---

### Anti-Pattern AP-02: Changing Response JSON Keys

```python
# ❌ NEVER do this without updating all frontend callers:
return jsonify({
    "weekly_labels": labels,  # was: "labels"
    "attendance_present": present,  # was: "present"
})

# Why: app.js accesses data.labels and data.present
# Result: Charts render empty
```

---

### Anti-Pattern AP-03: Running Schema.sql

```bash
# ❌ NEVER run this on a database with data:
mysql -u root mushref_db < backend/database/schema.sql

# Why: First lines of schema.sql:
# DROP TABLE IF EXISTS attendance;
# DROP TABLE IF EXISTS grades;
# ...
# This DELETES ALL DATA
```

---

### Anti-Pattern AP-04: Removing try/finally

```python
# ❌ NEVER write a route like this:
@dashboard_bp.route("/something", methods=["GET"])
def bad_endpoint():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT ...")
    result = cursor.fetchall()
    cursor.close()  # This line is NOT reached if execute() raises!
    db.close()      # This line is NOT reached if execute() raises!
    return jsonify(result)
```

---

### Anti-Pattern AP-05: Modifying Attendance Uniqueness

```python
# ❌ NEVER change this to regular INSERT:
cursor.execute(
    "INSERT INTO attendance_records (student_id, session_id, status) VALUES (%s, %s, 'present')",
    (student_id, session_id)
)
# ^ Without IGNORE, a duplicate scan raises IntegrityError

# ✅ Must stay as:
cursor.execute(
    "INSERT IGNORE INTO attendance_records (student_id, session_id, status) VALUES (%s, %s, 'present')",
    (student_id, session_id)
)
```

---

## CONTEXT LOADING CHECKLIST

Before modifying any file, an AI agent must:

```
[ ] 1. Read SYSTEM_INVARIANTS.md — identify which invariants the change might affect
[ ] 2. Read DEPENDENCY_GRAPH.md — identify all files that call or are called by the target file
[ ] 3. Read RISK_ANALYSIS.md — verify the file's risk level
[ ] 4. Read RUNTIME_CONTRACTS.md — verify which contracts the target function upholds
[ ] 5. Check DEVELOPER_WARNINGS.md — look for specific warnings about the target area
[ ] 6. Search app.js for any API endpoint URL being modified (Ctrl+F the path string)
[ ] 7. Search index.html for any DOM ID being modified
[ ] 8. Verify the try/finally pattern is preserved in all DB operations
[ ] 9. Verify response JSON structure is backward compatible
[ ] 10. Document the change with a comment including date and reason
```

---

## SAFE MODIFICATION SCOPE BY FILE

| File | What's Safe | What's Not Safe |
|---|---|---|
| `ai_engine.py` | Change weights, thresholds, add features | Rename `generate_insights()` or change its return structure |
| `nfc.py` | Add logging | Change route URL, remove role check |
| `config.py` | Add new config keys | Change JWT TTL while tokens exist, change DB defaults |
| `export.py` | Improve styling, add new export format | Change response content-type, change file naming |
| `password_reset.py` | Add delivery methods, improve templates | Change OTP hash algorithm (invalidates existing OTPs) |
| `style.css` | Add/modify styles | Remove `.active` class behavior |
| `ai_engine.py` | Tune weights, add features | Break `generate_insights()` return schema |
| Database | Add columns, add indexes, add tables | Drop/rename columns, change ENUMs, drop constraints |

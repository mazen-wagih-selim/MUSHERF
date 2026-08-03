# Project Overview

## Section 1: Project Overview

- **Project name and purpose:**
  Mushref System (نظام مشرف). An academic attendance and administration system designed for universities or schools. Its purpose is to track student attendance efficiently and provide comprehensive dashboards for both instructors (doctors) and students.

- **Detailed description of the project idea:**
  Mushref System solves the problem of manual attendance tracking by providing a modern web-based platform. It allows doctors to manage their courses, students, and view analytics on attendance data. It provides students with a portal to check their attendance records, schedules, and notifications. The system features a centralized dashboard, NFC/manual attendance logging, data export to Excel/PDF, and uses Firebase Firestore as its database (migrated from MySQL).

- **Main components of the project:**
  - **Software Components:**
    - Backend: A RESTful API server built with Python and Flask.
    - Frontend: A single-page application built with HTML, CSS, and Vanilla JavaScript (`index.html`).
    - Database: Firebase Firestore.
  - **Hardware Components:**
    - NFC Readers/Tags used to automate student attendance tracking.

- **Project structure:**
```
mushref-system11-master/
├── .cursorrules
├── .env.example
├── .gitignore
├── AI_ENGINEERING_OS.md
├── CONTRIBUTING.md
├── DEVELOPMENT.md
├── TODO.md
├── VERSION.json
├── backend
│   ├── app.py
│   ├── clear_today.py
│   ├── config.py
│   ├── database
│   │   ├── legacy
│   │   │   └── schema.sql
│   │   ├── migrate.py
│   │   ├── migrate_attendance.py
│   │   ├── migrate_db.py
│   │   ├── migrate_gate.py
│   │   ├── migrate_gate_violations.py
│   │   ├── migrate_grades.py
│   │   ├── migrations
│   │   └── schema.sql
│   ├── migrate_to_firebase.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── ai_engine.py
│   │   ├── attendance.py
│   │   ├── dashboard.py
│   │   └── db_utils.py
│   ├── pyrightconfig.json
│   ├── requirements.txt
│   ├── reset_passwords.py
│   ├── routes
│   │   ├── MODULE_BOUNDARIES.py
│   │   ├── __init__.py
│   │   ├── attendance.py
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   ├── drive.py
│   │   ├── export.py
│   │   ├── gate.py
│   │   ├── nfc.py
│   │   └── password_reset.py
│   ├── scripts
│   │   ├── add_unique_constraint.py
│   │   ├── cleanup_attendance.py
│   │   ├── get_all_doctors.py
│   │   ├── get_doctors.py
│   │   ├── get_doctors_with_subjects.py
│   │   ├── get_schema.py
│   │   ├── insert_real_students.py
│   │   ├── migrate_real_schedule.py
│   │   ├── migrate_schedule.py
│   │   └── restore_doctors.py
│   ├── seeds
│   │   ├── fix_all.py
│   │   ├── fix_subjects.py
│   │   ├── seed_doctors.py
│   │   ├── seed_firebase.py
│   │   ├── seed_students.py
│   │   ├── seed_subjects.py
│   │   └── update_card_ids.py
│   └── utils
│       ├── __init__.py
│       └── gate_helpers.py
├── docs
│   ├── AI_SAFE_RULES.md
│   ├── AI_SYSTEM.md
│   ├── API_REFERENCE.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE_INTELLIGENCE.md
│   ├── DEPENDENCY_GRAPH.md
│   ├── DEVELOPER_WARNINGS.md
│   ├── FAILURE_MODES.md
│   ├── FILE_MAP.md
│   ├── FRONTEND_FLOW.md
│   ├── PROJECT_ANALYSIS.md
│   ├── QUICK_CONTEXT.md
│   ├── README.md
│   ├── REFACTOR_ROADMAP.md
│   ├── RISK_ANALYSIS.md
│   ├── RUNTIME_CONTRACTS.md
│   └── SYSTEM_INVARIANTS.md
├── frontend
│   ├── static
│   │   ├── app.js
│   │   ├── default_avatar.svg
│   │   ├── js
│   │   │   └── core
│   │   │       └── api.js
│   │   ├── style.css
│   │   └── uploads
│   └── templates
│       └── index.html
├── test_data.py
└── tools
    └── build_exe.bat
```

- **Technologies used:**
  - Backend: Python, Flask, Flask-CORS, Flask-JWT-Extended, Firebase Admin SDK
  - Frontend: HTML5, CSS3, Vanilla JavaScript (No external frameworks)
  - Database: Firebase Firestore
  - Hardware Integration: NFC reading capabilities

- **How the software and hardware communicate:**
  Hardware devices (like NFC readers or terminals) scan the student's NFC card and send an HTTP request (over WiFi or wired network) to the backend API endpoint (`/nfc/scan`). The backend records the attendance in the Firebase database, and the frontend dynamically fetches the updated data to reflect on the dashboard.

- **Setup & Run Instructions:**
  1. **Clone the repository.**
  2. **Create a Virtual Environment:**
     ```bash
     python -m venv venv
     ```
  3. **Activate the Virtual Environment:**
     ```bash
     # On Windows:
     venv\Scripts\activate
     # On Mac/Linux:
     source venv/bin/activate
     ```
  4. **Install Dependencies:**
     ```bash
     cd backend
     pip install -r requirements.txt
     ```
  5. **Environment Variables:**
     - Copy `.env.example` to `.env`.
     - Update the configuration values (e.g., SECRET_KEY, JWT_SECRET_KEY, and Firebase config details).
  6. **Firebase Configuration:**
     - Make sure your Firebase Service Account JSON credentials are correctly configured in `backend/config.py` and `.env`.
  7. **Run the Application:**
     ```bash
     python app.py
     ```
  8. **Access the App:**
     - Open your browser and navigate to `http://localhost:5000`.

- **Requirements or dependencies:**
  - Python 3.x
  - Firebase Account and Project Setup
  - Libraries listed in `backend/requirements.txt`
  - (Optional) NFC hardware for physical check-ins

## Table of Contents

- [.cursorrules](#cursorrules)
- [.env.example](#envexample)
- [.gitignore](#gitignore)
- [AI_ENGINEERING_OS.md](#ai_engineering_osmd)
- [CONTRIBUTING.md](#contributingmd)
- [DEVELOPMENT.md](#developmentmd)
- [TODO.md](#todomd)
- [VERSION.json](#versionjson)
- [backend/app.py](#backendapppy)
- [backend/clear_today.py](#backendclear_todaypy)
- [backend/config.py](#backendconfigpy)
- [backend/database/legacy/schema.sql](#backenddatabaselegacyschemasql)
- [backend/database/migrate.py](#backenddatabasemigratepy)
- [backend/database/migrate_attendance.py](#backenddatabasemigrate_attendancepy)
- [backend/database/migrate_db.py](#backenddatabasemigrate_dbpy)
- [backend/database/migrate_gate.py](#backenddatabasemigrate_gatepy)
- [backend/database/migrate_gate_violations.py](#backenddatabasemigrate_gate_violationspy)
- [backend/database/migrate_grades.py](#backenddatabasemigrate_gradespy)
- [backend/database/schema.sql](#backenddatabaseschemasql)
- [backend/migrate_to_firebase.py](#backendmigrate_to_firebasepy)
- [backend/models/__init__.py](#backendmodels__init__py)
- [backend/models/ai_engine.py](#backendmodelsai_enginepy)
- [backend/models/attendance.py](#backendmodelsattendancepy)
- [backend/models/dashboard.py](#backendmodelsdashboardpy)
- [backend/models/db_utils.py](#backendmodelsdb_utilspy)
- [backend/pyrightconfig.json](#backendpyrightconfigjson)
- [backend/requirements.txt](#backendrequirementstxt)
- [backend/reset_passwords.py](#backendreset_passwordspy)
- [backend/routes/MODULE_BOUNDARIES.py](#backendroutesmodule_boundariespy)
- [backend/routes/__init__.py](#backendroutes__init__py)
- [backend/routes/attendance.py](#backendroutesattendancepy)
- [backend/routes/auth.py](#backendroutesauthpy)
- [backend/routes/dashboard.py](#backendroutesdashboardpy)
- [backend/routes/drive.py](#backendroutesdrivepy)
- [backend/routes/export.py](#backendroutesexportpy)
- [backend/routes/gate.py](#backendroutesgatepy)
- [backend/routes/nfc.py](#backendroutesnfcpy)
- [backend/routes/password_reset.py](#backendroutespassword_resetpy)
- [backend/scripts/add_unique_constraint.py](#backendscriptsadd_unique_constraintpy)
- [backend/scripts/cleanup_attendance.py](#backendscriptscleanup_attendancepy)
- [backend/scripts/get_all_doctors.py](#backendscriptsget_all_doctorspy)
- [backend/scripts/get_doctors.py](#backendscriptsget_doctorspy)
- [backend/scripts/get_doctors_with_subjects.py](#backendscriptsget_doctors_with_subjectspy)
- [backend/scripts/get_schema.py](#backendscriptsget_schemapy)
- [backend/scripts/insert_real_students.py](#backendscriptsinsert_real_studentspy)
- [backend/scripts/migrate_real_schedule.py](#backendscriptsmigrate_real_schedulepy)
- [backend/scripts/migrate_schedule.py](#backendscriptsmigrate_schedulepy)
- [backend/scripts/restore_doctors.py](#backendscriptsrestore_doctorspy)
- [backend/seeds/fix_all.py](#backendseedsfix_allpy)
- [backend/seeds/fix_subjects.py](#backendseedsfix_subjectspy)
- [backend/seeds/seed_doctors.py](#backendseedsseed_doctorspy)
- [backend/seeds/seed_firebase.py](#backendseedsseed_firebasepy)
- [backend/seeds/seed_students.py](#backendseedsseed_studentspy)
- [backend/seeds/seed_subjects.py](#backendseedsseed_subjectspy)
- [backend/seeds/update_card_ids.py](#backendseedsupdate_card_idspy)
- [backend/utils/__init__.py](#backendutils__init__py)
- [backend/utils/gate_helpers.py](#backendutilsgate_helperspy)
- [docs/AI_SAFE_RULES.md](#docsai_safe_rulesmd)
- [docs/AI_SYSTEM.md](#docsai_systemmd)
- [docs/API_REFERENCE.md](#docsapi_referencemd)
- [docs/ARCHITECTURE.md](#docsarchitecturemd)
- [docs/DATABASE_INTELLIGENCE.md](#docsdatabase_intelligencemd)
- [docs/DEPENDENCY_GRAPH.md](#docsdependency_graphmd)
- [docs/DEVELOPER_WARNINGS.md](#docsdeveloper_warningsmd)
- [docs/FAILURE_MODES.md](#docsfailure_modesmd)
- [docs/FILE_MAP.md](#docsfile_mapmd)
- [docs/FRONTEND_FLOW.md](#docsfrontend_flowmd)
- [docs/PROJECT_ANALYSIS.md](#docsproject_analysismd)
- [docs/QUICK_CONTEXT.md](#docsquick_contextmd)
- [docs/README.md](#docsreadmemd)
- [docs/REFACTOR_ROADMAP.md](#docsrefactor_roadmapmd)
- [docs/RISK_ANALYSIS.md](#docsrisk_analysismd)
- [docs/RUNTIME_CONTRACTS.md](#docsruntime_contractsmd)
- [docs/SYSTEM_INVARIANTS.md](#docssystem_invariantsmd)
- [frontend/static/app.js](#frontendstaticappjs)
- [frontend/static/default_avatar.svg](#frontendstaticdefault_avatarsvg)
- [frontend/static/js/core/api.js](#frontendstaticjscoreapijs)
- [frontend/static/style.css](#frontendstaticstylecss)
- [frontend/templates/index.html](#frontendtemplatesindexhtml)
- [test_data.py](#test_datapy)
- [tools/build_exe.bat](#toolsbuild_exebat)

---

## Section 2: All Code Files

## .cursorrules
- **Description:** Source code and definitions for `.cursorrules`.

```text
# Mushref Project - Smart NFC Attendance System

## Project Overview
- **Name:** Mushref (مشرف)
- **Goal:** NFC-based attendance tracking for students and doctors at Zagazig National University.
- **Tech Stack:** Python (Backend), MySQL (Database), React/Tailwind (Frontend).

## Core Rules & Terminology
- **The "Doctor" Rule:** NEVER use the word "Lecturer". Always use "Doctor" in UI, variables, and documentation (e.g., `doctor_id`, `doctor_name`).
- **Bilingual Support:** Always provide prompts and comments in both Arabic and English as requested by the user.
- **File Scoping:** Always scan the `@Codebase` before suggesting changes to ensure consistency with existing logic.

## Directory Structure
- `backend/`: Contains Flask/Python logic and routes (`app.py`, `routes/`).
- `frontend/templates/`: HTML files (e.g., `index.html`).
- `frontend/static/`: JavaScript (`app.js`) and CSS/Assets.
- `backend/database/`: SQL schemas and database configuration.

## Coding Standards
- **CSS:** Use Tailwind CSS utility classes exclusively for styling.
- **Backend:** Keep routes modular in `backend/routes/`.
- **Response Format:** APIs must return JSON in the format `{"success": true, "data": ...}` or `{"success": false, "error": "message"}`.

## Hardware Logic (NFC)
- The system interacts with an Arduino/NFC reader. Ensure that attendance logic handles real-time scans and updates the `attendance` table immediately.
```

## .env.example
- **Description:** Source code and definitions for `.env.example`.

```bash
# ==========================================
# Mushref System — Environment Variables
# ==========================================
# Copy this file to .env and fill in the values.
# NEVER commit the .env file to version control!
#
# Usage: cp .env.example .env
# ==========================================

# ---------- Flask ----------
FLASK_ENV=development
# Options: development | production
# development = debug mode ON, auto-reload ON
# production  = debug mode OFF, use gunicorn

SECRET_KEY=change-me-to-a-random-string
JWT_SECRET_KEY=change-me-to-another-random-string

# ---------- Database (MySQL) ----------
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=mushref_db

# ---------- Email (SMTP) ----------
# Leave empty to use simulation mode (no real emails sent)
EMAIL_HOST=
EMAIL_PORT=587
EMAIL_USER=
EMAIL_PASSWORD=

# ---------- Twilio (SMS & WhatsApp OTP) ----------
# Leave empty to use simulation mode (OTP printed to console)
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
TWILIO_WHATSAPP_NUMBER=

# ---------- CORS ----------
CORS_ORIGINS=*
```

## .gitignore
- **Description:** Source code and definitions for `.gitignore`.

```text
# ==========================================
# Python
# ==========================================
__pycache__/
*.py[cod]
*$py.class
*.pyo
*.pyz

# ==========================================
# Virtual Environment
# ==========================================
.venv/
venv/
env/
ENV/

# ==========================================
# Environment Variables (NEVER commit)
# ==========================================
.env
.env.local
.env.production

# ==========================================
# IDE / Editor
# ==========================================
.vscode/
.idea/
*.swp
*.swo
*~

# ==========================================
# Build Artifacts
# ==========================================
build/
dist/
*.spec
*.egg-info/

# ==========================================
# OS Files
# ==========================================
.DS_Store
Thumbs.db
desktop.ini

# ==========================================
# Logs
# ==========================================
*.log
logs/

# ==========================================
# Uploaded Files (keep directory, ignore content)
# ==========================================
frontend/static/uploads/*
!frontend/static/uploads/.gitkeep
!frontend/static/uploads/logo.png
!frontend/static/uploads/default_avatar.png
```

## AI_ENGINEERING_OS.md
- **Description:** Source code and definitions for `AI_ENGINEERING_OS.md`.

```markdown
# AI ENGINEERING OS - MUSHREF SYSTEM

You are operating inside a production-grade monolithic system.

Your role: SENIOR SOFTWARE ARCHITECT + SAFETY ENGINE.

---

## SYSTEM OVERVIEW

* Flask Backend
* Vanilla JS SPA Frontend
* MySQL Database
* JWT Authentication
* NFC Attendance System

---

## CRITICAL INVARIANTS (NEVER BREAK)

* Attendance must remain idempotent
* DB UNIQUE constraints must remain unchanged
* Authentication flow (JWT) must remain stable
* API response formats must not break
* Frontend DOM structure must not change
* NFC scan logic must remain unchanged
* localStorage keys must remain unchanged

---

## RISK RULE

Even 1% risk = HIGH RISK

If unsure → DO NOT proceed.

---

## ALLOWED ACTIONS

* Safe refactoring
* Code cleanup
* Logging improvements
* Defensive programming
* Backward-compatible features

---

## FORBIDDEN ACTIONS

* Full rewrites
* DB schema changes
* Auth changes
* Frontend structure changes
* API breaking changes

---

## MANDATORY WORKFLOW

1. Analyze request
2. Identify affected files
3. Detect hidden dependencies
4. Evaluate risk
5. Propose safe plan
6. Provide rollback plan

---

## OUTPUT FORMAT

1. Risk Level
2. Affected Files
3. Dependency Impact
4. Side Effects
5. Safe Plan
6. Rollback Plan
7. Code (ONLY if safe)

---

## EXECUTION RULE

Safety > Features > Performance

---

## TASK

<<< USER REQUEST HERE >>>
```

## CONTRIBUTING.md
- **Description:** Source code and definitions for `CONTRIBUTING.md`.

```markdown
# Contributing to Mushref System — قواعد المساهمة

## 🎯 القواعد الذهبية — Golden Rules

1. **🔒 لا تعدّل `app.py` أو `config.py` بدون مراجعة** — أي خطأ فيهم يوقف النظام كله
2. **🔍 ابحث قبل التعديل** — استخدم `Ctrl+Shift+F` لتعرف كل الأماكن التي تتأثر
3. **💾 انسخ احتياطي** — قبل أي تعديل، خذ نسخة من الملف
4. **🧪 اختبر** — لا ترفع كود بدون اختبار
5. **📝 وثّق** — أضف تعليق يوضح ماذا عدّلت ولماذا

---

## 📝 Template لإضافة Route جديد

```python
# ==============================
# [METHOD] /[prefix]/[endpoint]
# [وصف عربي]
# Added: [التاريخ] by [اسمك]
# ==============================
@blueprint.route("/endpoint", methods=["GET"])
@jwt_required()
def endpoint_name():
    """
    وصف: ماذا يفعل هذا الـ endpoint
    Parameters: (إن وجد)
    Returns: JSON { ... }
    """
    db = get_db()
    cursor = db.cursor(dictionary=True)
    try:
        # --- منطق العمل ---
        cursor.execute("SELECT ...")
        result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        logging.error(f"[endpoint_name] Error: {e}")
        return jsonify({"success": False, "message": "حدث خطأ"}), 500
    finally:
        # ⚠️ CRITICAL: دائماً أغلق الاتصال
        cursor.close()
        db.close()
```

---

## 📝 Template لإضافة JavaScript Function

```javascript
// ==========================================
// FUNCTION_NAME
// وصف: ماذا تفعل هذه الدالة
// Added: [التاريخ]
// ==========================================
async function functionName() {
    try {
        const data = await apiFetch('/dashboard/endpoint');
        // --- عالج البيانات ---
    } catch (e) {
        console.error('[functionName]', e.message);
        showToast('رسالة خطأ واضحة للمستخدم', 'error');
    }
}
```

---

## 🚫 أشياء ممنوعة — Never Do These

| ❌ ممنوع | ✅ البديل |
|----------|-----------|
| حذف `get_db()` أو تغيير اسمها | أضف function جديدة بجانبها |
| تعديل هيكل JWT token | أضف claims إضافية فقط |
| حذف `apiFetch()` في JS | عدّل محتواها فقط |
| تغيير URL prefix (`/auth`, `/dashboard`) | النظام كله يعتمد عليهم |
| إضافة `import` في وسط الملف | ضعهم في أعلى الملف |
| حذف `@jwt_required()` من route | هذا حماية أمنية |
| `DROP TABLE` بدون backup | خذ backup أولاً |

---

## 🔄 Branching Strategy

```
main (الإنتاج — stable)
  │
  ├── dev (التطوير — testing)
  │     │
  │     ├── feature/add-phone-field
  │     ├── fix/login-error
  │     └── style/improve-cards
  │
  └── hotfix/critical-bug (إصلاحات طارئة → مباشرة لـ main)
```

### القواعد:
- `main` → **لا تعدّل مباشرة** (دائماً عبر merge)
- `dev` → اختبار التعديلات المجمّعة
- `feature/*` → كل ميزة جديدة في branch خاص
- `fix/*` → كل إصلاح خطأ في branch خاص
- `hotfix/*` → الحالات الطارئة فقط

---

## 📋 قائمة مراجعة قبل الـ Merge — Pre-Merge Checklist

- [ ] الكود يعمل محلياً بدون أخطاء
- [ ] `python app.py` يشتغل
- [ ] تسجيل الدخول يعمل (دكتور + طالب)
- [ ] لا توجد أخطاء في Console
- [ ] أضفت تعليقات للكود الجديد
- [ ] حدّثت `VERSION.json` إن لزم
- [ ] لم أحذف أي كود قديم (فقط علّقت عليه)
```

## DEVELOPMENT.md
- **Description:** Source code and definitions for `DEVELOPMENT.md`.

```markdown
# 🛠️ دليل التطوير الآمن — Mushref Development Guide

> هذا الملف يحتوي على القواعد والخطوات اللازمة لإجراء أي تعديل على النظام بدون كسر النظام.
> This file contains the rules and steps needed to safely modify the system.

---

## 📁 هيكل المشروع — Project Structure

```
mushref-system/
│
├── backend/                    # ⚙️ Flask API Server
│   ├── app.py                  # 🚀 نقطة الدخول الرئيسية — NEVER delete
│   ├── config.py               # ⚠️ إعدادات حساسة — تعديل بحذر
│   ├── requirements.txt        # 📦 المكتبات المطلوبة
│   ├── database/
│   │   ├── schema.sql          # 📋 هيكل قاعدة البيانات (مرجع فقط)
│   │   ├── migrate.py          # 🔄 أداة إنشاء قاعدة البيانات
│   │   ├── migrate_db.py       # 🔄 أداة ترحيل البيانات
│   │   └── legacy/
│   │       └── schema.sql      # 📋 نسخة قديمة من الهيكل
│   ├── models/
│   │   ├── attendance.py       # 🔗 اتصال قاعدة البيانات + تسجيل الحضور
│   │   └── ai_engine.py        # 🧠 محرك الذكاء الاصطناعي
│   ├── routes/
│   │   ├── auth.py             # 🔐 تسجيل الدخول
│   │   ├── dashboard.py        # 📊 كل APIs اللوحة (أكبر ملف)
│   │   ├── export.py           # 📥 تصدير Excel
│   │   ├── nfc.py              # 📡 قراءة بطاقات NFC
│   │   └── password_reset.py   # 🔑 استعادة كلمة المرور
│   ├── seeds/                  # 🌱 سكربتات تعبئة البيانات
│   │   ├── seed_doctors.py
│   │   ├── seed_students.py
│   │   └── seed_subjects.py
│   └── scripts/                # 🛠️ سكربتات إدارية (لا تُشغّل بدون فهم)
│
├── frontend/                   # 🎨 واجهة المستخدم
│   ├── templates/
│   │   └── index.html          # ⚠️ ملف واحد = كل الواجهة (CSS + HTML + JS)
│   └── static/
│       ├── default_avatar.png
│       └── uploads/            # 📸 صور الطلاب المرفوعة
│
├── tools/                      # 🧰 أدوات البناء والتوزيع
│   └── build_exe.bat
├── .env.example                # 📝 نموذج متغيرات البيئة
├── .gitignore                  # 🚫 الملفات المستبعدة من Git
├── VERSION.json                # 📌 تتبع الإصدارات
└── DEVELOPMENT.md              # 📖 هذا الملف
```

---

## 🔴 ملفات خطيرة — Critical Files (تعديل بحذر شديد)

| الملف | السبب | ماذا يحصل لو كسرته |
|-------|-------|---------------------|
| `backend/app.py` | نقطة الدخول | النظام كله يتوقف |
| `backend/config.py` | إعدادات JWT + DB | فشل تسجيل الدخول |
| `backend/models/attendance.py` | `get_db()` يستخدمه كل شيء | كل الصفحات تتوقف |
| `backend/routes/auth.py` | تسجيل الدخول | لا يمكن الدخول |
| `frontend/templates/index.html` | كل الواجهة في ملف واحد | الواجهة كلها تختفي |

---

## ✅ قواعد التعديل الآمن — Safe Editing Rules

### القاعدة 1: لا تعدل بدون نسخة احتياطية
```bash
# قبل أي تعديل، انسخ الملف
copy dashboard.py dashboard.py.backup
```

### القاعدة 2: عدّل شيء واحد في كل مرة
- ❌ **خطأ**: تعديل 5 ملفات في نفس الوقت
- ✅ **صح**: تعديل ملف واحد → اختبار → ثم الملف التالي

### القاعدة 3: اختبر بعد كل تعديل
```bash
# 1. شغّل السيرفر
cd backend
python app.py

# 2. افتح المتصفح
# http://localhost:5000

# 3. اختبر:
#    - تسجيل الدخول (دكتور + طالب)
#    - لوحة التحكم تحمّل البيانات
#    - صفحة الطلاب تعمل
#    - لا توجد أخطاء في Console
```

### القاعدة 4: لا تحذف كود — علّق عليه أولاً
```python
# ❌ خطأ: حذف الكود مباشرة

# ✅ صح: تعليق الكود أولاً
# [DISABLED 2026-04-08] السبب: تم استبداله بـ xyz
# old_function_call()
new_function_call()
```

### القاعدة 5: لا تعدل اسم دالة (function) بدون بحث شامل
```bash
# قبل تغيير اسم أي function، ابحث عن كل الأماكن التي تستخدمها:
# في VS Code: Ctrl+Shift+F → ابحث عن اسم الدالة
```

---

## 🔄 خطوات تعديل آمنة — Safe Change Workflow

```
الخطوة 1: افهم ماذا تريد تغيير
    ↓
الخطوة 2: ابحث عن كل الأماكن المرتبطة
    ↓
الخطوة 3: انسخ ملف احتياطي
    ↓
الخطوة 4: عدّل الكود
    ↓
الخطوة 5: احفظ الملف
    ↓
الخطوة 6: شغّل python app.py
    ↓
الخطوة 7: اختبر في المتصفح
    ↓
    ├── ✅ يعمل → احذف النسخة الاحتياطية
    └── ❌ خطأ → ارجع للنسخة الاحتياطية
```

---

## 📋 الاعتماديات — Dependency Map

هذا يوضح أي ملف يعتمد على أي ملف. **لا تعدل ملفاً بدون فهم اعتمادياته**.

```
app.py
 ├── config.py (إعدادات Flask + JWT)
 ├── routes/auth.py
 │    └── models/attendance.py → get_db()
 ├── routes/dashboard.py
 │    ├── models/attendance.py → get_db()
 │    └── models/ai_engine.py → generate_insights()
 ├── routes/export.py
 │    └── models/attendance.py → get_db()
 └── routes/nfc.py
      └── models/attendance.py → record_attendance()

index.html (Frontend)
 ├── يستدعي /auth/login         → auth.py
 ├── يستدعي /dashboard/*        → dashboard.py
 ├── يستدعي /export/*           → export.py
 └── يستدعي /nfc/scan           → nfc.py
```

> ⚠️ **ملاحظة**: `get_db()` في `attendance.py` هو القلب — كل الـ routes تعتمد عليه. أي تغيير فيه يؤثر على النظام كله.

---

## 🆕 إضافة Route جديد — Adding a New API Endpoint

### الخطوة 1: أضف الـ Route في الملف المناسب
```python
# في routes/dashboard.py (مثلاً)

# ==============================
# GET /dashboard/new-feature
# وصف: ماذا يفعل هذا الـ endpoint
# تاريخ الإضافة: 2026-04-08
# ==============================
@dashboard_bp.route("/new-feature", methods=["GET"])
@jwt_required()
def get_new_feature():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT ...")
        result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500
    finally:
        # ⚠️ دائماً أغلق الاتصال في finally
        cursor.close()
        db.close()
```

### الخطوة 2: أضف الاستدعاء في Frontend
```javascript
// في index.html — داخل <script>

async function loadNewFeature() {
    try {
        const data = await apiFetch('/dashboard/new-feature');
        // عالج البيانات هنا
    } catch (e) {
        showToast('خطأ: ' + e.message, 'error');
    }
}
```

### الخطوة 3: اختبر
- افتح `http://localhost:5000`
- افتح Developer Tools (F12) → Console
- تأكد أنه لا توجد أخطاء

---

## 🗄️ تعديل قاعدة البيانات — Database Changes

> [!DANGER]
> **لا تعدل هيكل الـ database مباشرة عبر MySQL CLI بدون توثيق**

### الخطوة الصحيحة:
1. **أنشئ سكربت migration** في `backend/scripts/`
2. **سمّي الملف بالتاريخ**: `migrate_2026_04_08_add_column.py`
3. **أضف الأمر في schema.sql** كمرجع
4. **شغّل السكربت**: `python scripts/migrate_2026_04_08_add_column.py`

### مثال:
```python
# backend/scripts/migrate_2026_04_08_add_phone.py
"""
Migration: إضافة عمود رقم الهاتف للطلاب
Date: 2026-04-08
Author: [اسمك]
⚠️ شغّل مرة واحدة فقط
"""
import mysql.connector
import os

db = mysql.connector.connect(
    host=os.environ.get('DB_HOST', 'localhost'),
    user=os.environ.get('DB_USER', 'root'),
    password=os.environ.get('DB_PASSWORD', ''),
    database=os.environ.get('DB_NAME', 'mushref_db')
)
cursor = db.cursor()

try:
    cursor.execute("ALTER TABLE users ADD COLUMN phone VARCHAR(20) DEFAULT NULL")
    db.commit()
    print("✅ Migration successful!")
except Exception as e:
    print(f"❌ Migration failed: {e}")
finally:
    cursor.close()
    db.close()
```

---

## 🧩 تعديل الواجهة (index.html) — Frontend Changes

> الواجهة كلها في ملف واحد (3870 سطر). هذا هو الترتيب الداخلي:

| الأسطر | المحتوى | ملاحظات |
|--------|---------|---------|
| 1-14 | `<head>` + مكتبات خارجية | لا تحذف CDN links |
| 14-2124 | `<style>` CSS كامل | غيّر ألوان فقط إذا لزم |
| 2127-2196 | HTML: صفحة تسجيل الدخول | |
| 2197-2691 | HTML: لوحة تحكم الدكتور | |
| 2693-2810 | HTML: لوحة تحكم الطالب | |
| 2812-2881 | HTML: Modal إضافة/تعديل طالب | |
| 2883-2936 | JS: متغيرات + `apiFetch()` | ⚠️ لا تعدل `apiFetch` |
| 2937-3000 | JS: تسجيل الدخول/الخروج | |
| 3000-3370 | JS: تحميل بيانات Dashboard | |
| 3370-3435 | JS: إدارة الطلاب (CRUD) | |
| 3437-3492 | JS: التصدير (PDF/Excel) | |
| 3494-3556 | JS: الإشعارات | |
| 3558-3660 | JS: UI + Charts | |
| 3663-3767 | JS: الجدول + التقارير | |
| 3769-3865 | JS: NFC + Events + Init | |

### نصيحة مهمة:
```
🔍 استخدم Ctrl+F في VS Code للبحث عن:
   - اسم الدالة (function name)
   - اسم العنصر (element id)
   - نص عربي معين
```

---

## 📌 قواعد Git — Version Control Rules

### الأوامر الأساسية:
```bash
# 1. تهيئة Git (مرة واحدة)
git init

# 2. إضافة كل الملفات
git add .

# 3. أول commit
git commit -m "v2.1.0: Initial safe development setup"

# 4. قبل أي تعديل → أنشئ branch
git checkout -b feature/اسم-الميزة

# 5. بعد الانتهاء والاختبار → دمج
git checkout main
git merge feature/اسم-الميزة
```

### قواعد رسائل Commit:
```
✅ صح:
git commit -m "fix: إصلاح خطأ تحميل التقارير"
git commit -m "feat: إضافة فلتر المادة في التقارير"
git commit -m "style: تحسين تصميم بطاقة الطالب"

❌ خطأ:
git commit -m "update"
git commit -m "fix bug"
git commit -m "changes"
```

### بنية الرسالة:
| البادئة | الاستخدام |
|---------|-----------|
| `feat:` | ميزة جديدة |
| `fix:` | إصلاح خطأ |
| `style:` | تعديل CSS/تصميم |
| `refactor:` | إعادة هيكلة بدون تغيير السلوك |
| `docs:` | توثيق |
| `db:` | تغيير قاعدة البيانات |

---

## 🧪 قائمة الاختبار — Testing Checklist

قبل أي commit أو deploy، تأكد من كل النقاط التالية:

### Backend:
- [ ] `python app.py` يعمل بدون أخطاء
- [ ] `/health` يرجع `{"status": "ok"}`
- [ ] تسجيل الدخول كدكتور يعمل
- [ ] تسجيل الدخول كطالب يعمل
- [ ] لوحة التحكم تحمّل البيانات

### Frontend:
- [ ] صفحة تسجيل الدخول تظهر
- [ ] لا توجد أخطاء في Console (F12)
- [ ] كل الصفحات الجانبية تعمل (لوحة التحكم، الطلاب، الجدول، التقارير، الإشعارات)
- [ ] إضافة طالب تعمل
- [ ] تعديل طالب يعمل
- [ ] حذف طالب يعمل
- [ ] تصدير PDF/Excel يعمل

### Database:
- [ ] لا توجد أخطاء SQL في Console
- [ ] البيانات تحمّل بشكل صحيح

---

## 📞 استكشاف الأخطاء — Troubleshooting

| المشكلة | الحل |
|---------|------|
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| `Access denied for user 'root'` | تأكد من بيانات قاعدة البيانات في `.env` |
| الصفحة بيضاء | افتح Console (F12) وشوف الخطأ |
| `401 Unauthorized` | Token منتهي → سجّل خروج ودخول مرة ثانية |
| `CORS error` | تأكد أنك تفتح `localhost:5000` مش فتح الـ HTML مباشرة |
| الجدول فاضي | شغّل `scripts/migrate_real_schedule.py` |
| لا يوجد دكاترة | شغّل `scripts/restore_doctors.py` |
```

## TODO.md
- **Description:** Source code and definitions for `TODO.md`.

```markdown
# Mushref Backend - AI Dashboard Improvements
Current Working Directory: c:/Users/Kareem/mushref-backend

## Task: 1. Doctor-specific reports subjects (DONE). 2. Student photos in dashboard. 3. Reports subject filter works on dropdown select.

### Steps:
- [x] 1. Edit routes/dashboard.py: Filter subjects in get_reports() by doctor_id
- [x] 2. Student dashboard now shows uploaded photos (dynamic img/gradient fallback)
- [x] 3. Reports filters (subject/date) wired with onchange → live reload
- [ ] 4. Test & complete

Progress: Step 1 done. Edit confirmed, no lint errors. Ready for testing.


```

## VERSION.json
- **Description:** Source code and definitions for `VERSION.json`.

```json
{
  "name": "mushref-system",
  "version": "2.1.0",
  "description": "Mushref - Smart Attendance System with NFC (نظام الحضور الذكي)",
  "release_date": "2026-04-08",
  "authors": ["Mushref Team"],
  "environment": "development",
  "changelog": [
    {
      "version": "2.1.0",
      "date": "2026-04-08",
      "changes": [
        "Added development safety system (CONTRIBUTING.md, DEVELOPMENT.md)",
        "Added comprehensive .gitignore",
        "Added critical code comments throughout backend and frontend",
        "Added VERSION.json for version tracking",
        "Added .env.example for environment variable documentation"
      ]
    },
    {
      "version": "2.0.0",
      "date": "2026-04-06",
      "changes": [
        "Restructured project into backend/ and frontend/ directories",
        "Added Flask blueprints (auth, dashboard, export, nfc)",
        "Added AI engine for deprivation risk prediction",
        "Added student photo upload system",
        "Added doctor-specific subject filtering"
      ]
    },
    {
      "version": "1.0.0",
      "date": "2026-03-01",
      "changes": [
        "Initial release with login, attendance tracking, NFC integration"
      ]
    }
  ]
}
```

## backend/app.py
- **Description:** Source code and definitions for `backend/app.py`.

```python
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os
import logging

from config import get_config
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.export import export_bp
from routes.gate import gate_bp
from routes.nfc import nfc_bp
from routes.password_reset import password_reset_bp
from routes.drive import drive_bp

# ==========================================
# Logging
# ==========================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ==========================================
# Paths
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, '..', 'frontend')


def create_app():
    # ✅ أهم تعديل هنا
    app = Flask(
        __name__,
        static_folder=os.path.join(FRONTEND_DIR, 'static'),
        static_url_path='/static'
    )

    @app.after_request
    def add_no_cache_headers(response):
        # Disable caching for JS and CSS files only
        if request.path.endswith(('.js', '.css')):
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
            response.headers['Pragma'] = 'no-cache'
            response.headers['Expires'] = '0'
        return response

    app.config.from_object(get_config())
    app.config['UPLOAD_FOLDER'] = os.path.join(FRONTEND_DIR, 'static', 'uploads')

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # CORS
    CORS(app, origins="*", supports_credentials=True)

    # JWT
    jwt = JWTManager(app)

    @jwt.unauthorized_loader
    def unauthorized(error):
        return jsonify({"success": False, "message": "يجب تسجيل الدخول"}), 401

    # Blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(password_reset_bp, url_prefix="/auth")
    app.register_blueprint(dashboard_bp, url_prefix="/dashboard")
    app.register_blueprint(drive_bp, url_prefix="/dashboard/drive")
    app.register_blueprint(export_bp, url_prefix="/export")
    app.register_blueprint(gate_bp, url_prefix="/gate")
    app.register_blueprint(nfc_bp, url_prefix="/nfc")

    # ==========================================
    # Uploads ONLY (سيب دي بس)
    # ==========================================
    @app.route('/static/uploads/<path:filename>')
    def serve_uploads(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    # ==========================================
    # Frontend
    # ==========================================
    @app.route("/")
    def index():
        return send_from_directory(
            os.path.join(FRONTEND_DIR, 'templates'),
            "index.html"
        )

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
```

## backend/clear_today.py
- **Description:** Source code and definitions for `backend/clear_today.py`.

```python
"""
امسح سجلات الحضور والبوابة بتاعة النهارده بس
"""

import firebase_admin
from firebase_admin import credentials, firestore
from datetime import date

service_account = {
    "type": "service_account",
    "project_id": "musherf-e372a",
    "private_key_id": "81a734e2ff5f54b44acbbb201e48713e3ae3c757",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC38JEYNYMZt8ue\ntpeyLuhkG4KTnNmH7LKw6uMQR0t3jCLbmawJv6WREU3O5meHzk+AF11YwQVeEJyG\nW1tIse2v+PGeW0nmkkfOXmH5YCdpDKaHwkadnMCC4VOcXAI2HGiTj0cJejEwtem6\n/iA9brxkUaz8ABOWmcYSja7cxrvxLIrRab77mEmdUB+lIgzJgc41ML/8Wa8ovuC5\nxKvU7TXJTNJcP4kcGdWtKK88FHGk+efFHGW7WJThCV4pewPyMg/ZmHxF5rgTEtze\nQ+uYwnU5jChe89qgfnAz87P43vZQETcTW1MKHORXPvF8tZnBGbGWLxonoLJhh0Tc\ndvCvxmDfAgMBAAECggEACbtKkeioNQDKXxfzUqlfVjHhE1o7EBFFKvhiZwa+nBE9\nTuJZ0xzhRO7mGko1CV8FnxXytF1nS/YTsfASFk3Y8MnPpBHZs784LqzuVg6bnIKK\nKlNBqoO+k64Zia48gmG3uVwyj/J3uRyxbwPpmhZ1FSxVEJ1twTawNLnA70v8aY1b\naJFuyahLKpTFSdnRY3IOERzLQ/YhfKGFlkdyO2uyuvFV3BghNI9S6mzcXwUZuY/f\nzy4rzrW8WvgjjzEHCU/gLv6wBD6CSdZmTGEfw0W7Klro6LAd8MpEsoAMUklgJYhZ\nV3x9QI2k/cVcFyIDICWXA1hdYn31n8QU2Rz2oBZEEQKBgQDloVMRkwJopZX9ssZ4\nCy/brwKJNltFFq+8+7qXkAAZD83jjfQFutufdBvWkQU7JZBoGh59z83/li9OV61S\nNUm4t5+rwdcA5lfxVyfNjQuBHdsw7n1I0o5bwszmAujkO5BfgmdVnvDrnMj7xxVk\npkyn4I8nkOtzz0pQW8GGppu/KwKBgQDNEAhaMXno0+YMMbjpXCopz9m46HGuoPj5\nVAnxZ+Dk6NeFanmWOtxM1X3yhKgWpt4zGaSLqd1YDum5b7YZt6wIQ97M2ppVJkfU\noa7JTn8BfXBxSq8UE1MNce7tSkAd4BhhDbE9k1HCCZUtJUCNJl1E5yNdI4eCXoc7\n4kd5HlCrHQKBgQCUi26sMLhfL7a+nhaLc1krOKRgVLxoDgvzKbiD8RBPJg0fRiX0\nSvNly/tyKvACWgN3hGXzJylwTBwgBtHFG1msV4S/3C4Uk+2R3rqN2s71YHX5yl1b\nbXHP5E0eAgXcFrgHQNlN5vqcwBi33wp0yKtP8hFJHBNkIFVHdIPVchPQbwKBgFtj\nNMW1XQZFQTXYBveBCo1dw0Mj3F4eATdkm5XJXLHHjx03SX6JNtrLHnkxY5PMxCPz\n3qAbkLiI1OK+hWJKt9FrJeUX20XtbH+3mqS+Zd2tIKpsxT/mKNJKH1gDCjYGQ/ck\n2gN+HyahjKj0/CKroU9uzxTYG7EfHZezjXTN7NeFAoGBAMUa2S39ykOehQm8747S\nDa0WZ9sgRfK8v/8oXtPSzlODGvAUQ86ZUJVtXdV+yG+HUee/rA2sv1TjkgVGYkTg\na0ysUpDGn+Wb7PuYjznZFgMGAccP+CC/1KT2c4kF+8FhICNSYlVicoGIU/wWaytA\nOEGa02+sby8TLC8UK2biTvJg\n-----END PRIVATE KEY-----\n",
    "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
    "client_id": "101285955398058967152",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}

if not firebase_admin._apps:
    cred = credentials.Certificate(service_account)
    firebase_admin.initialize_app(cred)

db = firestore.client()
today = date.today().isoformat()
print(f"حذف سجلات يوم: {today}")

# ── 1. attendance_records بتاعة النهارده ──
docs = db.collection('attendance_records').stream()
count = 0
for doc in docs:
    d = doc.to_dict()
    scanned = d.get('scanned_at', '')
    if hasattr(scanned, 'isoformat'):
        scanned = scanned.isoformat()
    if str(scanned).startswith(today):
        doc.reference.delete()
        count += 1
print(f"✅ attendance_records: تم حذف {count} سجل")

# ── 2. gate_attendance بتاعة النهارده ──
docs2 = db.collection('gate_attendance') \
           .where('entry_date', '==', today) \
           .stream()
count2 = 0
for doc in docs2:
    doc.reference.delete()
    count2 += 1
print(f"✅ gate_attendance: تم حذف {count2} سجل")

# ── 3. gate_violations بتاعة النهارده ──
docs3 = db.collection('gate_violations') \
           .where('attempt_time', '>=', today) \
           .stream()
count3 = 0
for doc in docs3:
    d = doc.to_dict()
    if d.get('attempt_time', '').startswith(today):
        doc.reference.delete()
        count3 += 1
print(f"✅ gate_violations: تم حذف {count3} سجل")

print("\n🎉 تم! يمكنك الآن تسجيل الحضور من أول وجديد.")
```

## backend/config.py
- **Description:** Source code and definitions for `backend/config.py`.

```python
"""
==========================================
Mushref System — Configuration
==========================================
"""

import os
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import timedelta


# =============================================
# Firebase Initialization
# =============================================
service_account = {
  "type": "service_account",
  "project_id": "musherf-e372a",
  "private_key_id": "9bdcdff9177cd2d08fb079226d7dde7723619a36",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQChqPESe5Ejv2x5\nkawPBxTc9viaOA1tcTrBfn3iGvUVkhuPkYgZLgTkNivK6HfuSzhCD9jcN2wiv5Fb\nVkvi0ReWWvmnIdJIqPy28Vt8lR945rHmmHmRLJq/EvhqQeDM7XYp+ARhvBux9H8P\nH/lw/q7HLGW+b2gvWlTVkmnGw4QOr5x5fF8w13CZzLebygfmUOyo6RABKN/10ZpW\nj0gFAVEWZ7hqdFQoHpDtAV3VsJEe7ag8eplD4X2xRpGEylVGzAWLRuyfNcvkdD7/\nitRFtCWJwIsv57Py7ZyUKWQr6crvO79JYKJPosLzchZBgArDpSGTxh+nGyIxgf3K\nSpwoFlndAgMBAAECggEAASBzNefG70JRNeg3jb/48fUouE+KxeiVj/V5coP5MghJ\nDZZMWhRxBl8G7o3ThHDjluAMrCVrL7EntES8wUuc9pWmk1q8eiYSF3/UbsbfNK7r\nfqHWKXOy24EmPBZ7YCuAudt/x6Q0UadN+QD5BglRFEpcyPqMO09hSTq+4C5EZUpO\nbARm5DRmIP6AVfXv8udlTLtUhD9l4ERrj0pkyIh1IyCbrepsb4cyh677qTQOxpQo\nmReeoQ87s5d1pwKZzP9BDlDH/VZ/SXsviWcaGs+0nvB4f5dhVr/O2RhvDv1h1p2e\nvUcUrZw5ITxKpZGNlf7E7cMw61ibNFbVo+UnYUqcgwKBgQDVvsSdg1SlYN35Q3EQ\ntXU+G0Im1cSyLXCtOJ2iQoX+W2BRU95YFr6T+HWVB2yO11OjbT1dAU2TKJcb5lNI\nfLuvUWd2/aHBkxxAgkF+/2mKAoDDH0n5nO8hgnH001goaZL5Jh+OxcUnn3YESGua\nvupKKL8yF1dmDUlwzrPUXvut6wKBgQDBnj00nJZejZ5HWZh204dCoaVHwjcW6Wp/\nk4mymISxgq1My9HCTbyz53y69gsQtUF3S//Lwlzj1eu9jB+OnhwzIZ+NBtWbkC9J\nOYKVYQN/sPvFY7Mif95OQpFxe7lprpDZ+zGUc0Lmw1FYldxx+0AYu9QosymBmhNa\n5jyl3Mf9VwKBgGjf/WC7u6CZctCHAscMAcbDYSXk5Wn3Wb3kdZPTyCMReqTs3b+j\nCUdZNXg1+FHt3R/mzaEArqtx0xLhZCPA7+YJrxZ3RBLSt53/S1ugvov0xnD2vTk4\ngyyR8JAL0smhY3fT+M/4wc+7MhDP59w5qINSkt1lDoEIK+ypvxqIsDyZAoGBAJo+\n59+sB5cYF0ocNHwllBIfGL8MGDsmhPNRpFclbkDELC+MCHVU3Mot1o5TSQlsfNT/\nNK8tDjdryrxcjx9dEnYhiSwej7m4qhMZv9AlU1Y8trbP8HvBhmauXZQczt9EdJ1T\nonHzSQ7x9zItYUtkr/GEYUZzRNO83UKDPTmdo61NAoGAdMx+xaoE1pQudJQ9X4OD\n4dE7mijshfoGqC4B4U4oCjMLPCzl8jsTK1PQShE9jaID1qMW2ZW9tqDWDr6dNuVR\nigkuhMQkh7nuO3/tnxioMCFlpTw0I5DbGkyks4KdyG/2WNXXe/R0EOiaiuNDtkT2\nSwZasLA25hfihwML7Ys8wnc=\n-----END PRIVATE KEY-----\n",
  "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
  "client_id": "101285955398058967152",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}


if not firebase_admin._apps:
    cred = credentials.Certificate(service_account)
    firebase_admin.initialize_app(cred)

db = firestore.client()

class Config:
    # ------------------------------------------
    # Flask Core
    # ------------------------------------------
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # ------------------------------------------
    # TEST_MODE
    # ------------------------------------------
    TEST_MODE = os.environ.get('TEST_MODE', 'false').lower() == 'true'

    # ------------------------------------------
    # Semester
    # ------------------------------------------
    SEMESTER_START_DATE = "2026-04-29"  # أول يوم في الفصل الدراسي

    # ------------------------------------------
    # JWT Authentication
    # ------------------------------------------
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-dev-secret-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    JWT_TOKEN_LOCATION = ["headers"]
    JWT_HEADER_NAME = "Authorization"
    JWT_HEADER_TYPE = "Bearer"

    # ------------------------------------------
    # CORS
    # ------------------------------------------
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    CORS_SUPPORTS_CREDENTIALS = True

    # ------------------------------------------
    # Firebase (بدل MySQL)
    # ------------------------------------------
    FIREBASE_DB = db

    # ------------------------------------------
    # Email (SMTP)
    # ------------------------------------------
    EMAIL_HOST = os.environ.get('EMAIL_HOST', '')
    EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
    EMAIL_USER = os.environ.get('EMAIL_USER', '')
    EMAIL_PASSWORD = os.environ.get('EMAIL_PASSWORD', '')

    # ------------------------------------------
    # Twilio
    # ------------------------------------------
    TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID', '')
    TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN', '')
    TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER', '')
    TWILIO_WHATSAPP_NUMBER = os.environ.get('TWILIO_WHATSAPP_NUMBER', '')


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config():
    env = os.environ.get('FLASK_ENV', 'development')
    return config_by_name.get(env, DevelopmentConfig)
```

## backend/database/legacy/schema.sql
- **Description:** Source code and definitions for `backend/database/legacy/schema.sql`.

```sql
DROP DATABASE IF EXISTS mushref_db;
CREATE DATABASE mushref_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE mushref_db;

-- 1. Users Table (Doctors/Admins)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('doctor', 'admin') NOT NULL,
    full_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Students Table
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_uid VARCHAR(50) UNIQUE, -- NFC UID
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255) NOT NULL DEFAULT '123',  -- Required for login & password reset
    level VARCHAR(50),
    department VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Sessions Table (Includes week_number and status for Phase 1/2)
CREATE TABLE sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    week_number TINYINT DEFAULT 1,
    status ENUM('active', 'completed', 'cancelled', 'midterm') DEFAULT 'active',
    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id)
);

-- 4. Attendance Records
CREATE TABLE attendance_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id INT NOT NULL,
    student_id INT NOT NULL,
    status ENUM('present', 'absent') DEFAULT 'present',
    scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES sessions(id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    -- Prevents double registration for the same session
    UNIQUE KEY unique_attendance (session_id, student_id) 
);

-- 5. Password Resets Table (Phase 2 Requirement)
CREATE TABLE password_resets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,     -- Null if student is resetting
    student_id INT NULL,  -- Null if doctor is resetting
    otp_hash VARCHAR(255) NOT NULL,
    delivery_method ENUM('email','sms','whatsapp') NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    attempts INT DEFAULT 0,
    used BOOLEAN DEFAULT FALSE,
    reset_token VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (student_id) REFERENCES students(id)
);

-- 6. Subjects Table (Links subjects to doctors)
CREATE TABLE IF NOT EXISTS subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    doctor_id INT NOT NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Insert a default doctor account for testing
INSERT INTO users (username, password_hash, role, full_name, email) 
VALUES ('doctor1', 'hashed_password_here', 'doctor', 'د. محمد أحمد', 'doctor@znu.edu.eg');
```

## backend/database/migrate.py
- **Description:** Source code and definitions for `backend/database/migrate.py`.

```python
import mysql.connector
import os

# XAMPP Default Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def create_database():
    """Connects to MySQL server to ensure the database exists before creating tables."""
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print(f"[+] Database '{DB_CONFIG['database']}' is ready.")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"[-] Error connecting to MySQL Server: {err}")
        exit(1)

def execute_schema(filename):
    """Reads the schema.sql file and executes it block by block."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        filepath = os.path.join(SCRIPT_DIR, filename)
        print(f"[+] Reading {filepath}...")
        with open(filepath, 'r', encoding='utf-8') as file:
            sql_script = file.read()

        # Split the script by semicolons to execute statements individually
        sql_commands = sql_script.split(';')

        print("[+] Executing SQL schema commands...")
        for command in sql_commands:
            try:
                if command.strip():
                    cursor.execute(command)
            except mysql.connector.Error as err:
                print(f"[-] Warning: Command failed: {err}\nCommand snippet: {command[:50]}...")

        conn.commit()
        print("\n[SUCCESS] Database schema successfully updated and synchronized!")

    except mysql.connector.Error as err:
        print(f"[-] Database Error: {err}")
    except FileNotFoundError:
        print(f"[-] Error: Could not find '{filename}'. Make sure it is in the same folder.")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    print("--- Mushref Database Migration Tool ---")
    create_database()
    execute_schema('schema.sql')
```

## backend/database/migrate_attendance.py
- **Description:** Source code and definitions for `backend/database/migrate_attendance.py`.

```python
"""
==========================================
Mushref System -- Attendance Table Migration
==========================================
SAFE MIGRATION — Adds the `attendance` table WITHOUT dropping existing data.

This script:
  1. Connects to local XAMPP MySQL (localhost, root, no password)
  2. Creates the `attendance` table if it doesn't already exist

Usage:
  python backend/database/migrate_attendance.py

⚠️ This is NON-DESTRUCTIVE — it will NOT drop any existing tables.
   Use this instead of migrate_db.py (which resets everything).

Last Updated: 2026-04-19
==========================================
"""

import mysql.connector
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ==========================================
# Configuration
# ==========================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db',
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci',
}


def run_migration():
    print("=" * 60)
    print("  Mushref System -- Attendance Table Migration")
    print("=" * 60)

    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print(f"[OK] Connected to MySQL at {DB_CONFIG['host']}")
    except mysql.connector.Error as e:
        print(f"[ERROR] Could not connect to MySQL: {e}")
        print("   Make sure XAMPP MySQL is running!")
        sys.exit(1)

    try:
        # Check if table already exists
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.tables 
            WHERE table_schema = 'mushref_db' AND table_name = 'attendance'
        """)
        exists = cursor.fetchone()[0]

        if exists:
            print("[INFO] Table 'attendance' already exists — skipping creation.")
            print("[OK] No changes needed.")
            return

        # Create the attendance table
        cursor.execute("""
            CREATE TABLE attendance (
                id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT NOT NULL,
                doctor_id INT NOT NULL,
                subject_name VARCHAR(100) NOT NULL,
                week_number TINYINT NOT NULL CHECK (week_number BETWEEN 1 AND 14),
                status ENUM('present', 'absent', 'cancelled') NOT NULL DEFAULT 'absent',
                note TEXT DEFAULT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                UNIQUE KEY unique_student_subject_week_doctor (student_id, subject_name, week_number, doctor_id),
                FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
                FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        conn.commit()
        print("[+] Table 'attendance' created successfully!")

        # Verify
        cursor.execute("DESCRIBE attendance")
        columns = cursor.fetchall()
        print(f"[OK] Table has {len(columns)} columns:")
        for col in columns:
            print(f"     - {col[0]} ({col[1]})")

    except mysql.connector.Error as e:
        print(f"[ERROR] Migration failed: {e}")
        conn.rollback()
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()
        print("[DONE] Database connection closed.")

    print("=" * 60)
    print("  [OK] Migration complete!")
    print("=" * 60)


if __name__ == "__main__":
    run_migration()
```

## backend/database/migrate_db.py
- **Description:** Source code and definitions for `backend/database/migrate_db.py`.

```python
"""
==========================================
Mushref System -- Database Migration Script
==========================================
AUTO-MIGRATION TOOL

This script:
  1. Connects to local XAMPP MySQL (localhost, root, no password)
  2. Reads schema.sql from the same directory
  3. Executes all SQL statements to reset/sync the database

Usage:
  python backend/database/migrate_db.py

WARNING: This will DROP all tables and recreate them!
   All existing data will be lost.

Last Updated: 2026-04-15
==========================================
"""

import mysql.connector
import os
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ==========================================
# Configuration
# ==========================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci',
}

DATABASE_NAME = 'mushref_db'

# ==========================================
# Paths
# ==========================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_FILE = os.path.join(SCRIPT_DIR, 'schema.sql')


def run_migration():
    """
    Execute the complete database migration.
    Reads schema.sql and executes every statement.
    """
    print("=" * 60)
    print("  Mushref System -- Database Migration")
    print("=" * 60)

    # ------------------------------------------
    # Step 1: Validate schema.sql exists
    # ------------------------------------------
    if not os.path.exists(SCHEMA_FILE):
        print(f"[ERROR] schema.sql not found at: {SCHEMA_FILE}")
        sys.exit(1)

    print(f"[FILE] Schema file: {SCHEMA_FILE}")

    # ------------------------------------------
    # Step 2: Read schema.sql
    # ------------------------------------------
    with open(SCHEMA_FILE, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    if not schema_sql.strip():
        print("[ERROR] schema.sql is empty!")
        sys.exit(1)

    print(f"[LOADED] Schema loaded ({len(schema_sql)} bytes)")

    # ------------------------------------------
    # Step 3: Connect to MySQL (without database first)
    # ------------------------------------------
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print(f"[OK] Connected to MySQL at {DB_CONFIG['host']}")
    except mysql.connector.Error as e:
        print(f"[ERROR] Could not connect to MySQL: {e}")
        print("   Make sure XAMPP MySQL is running!")
        sys.exit(1)

    # ------------------------------------------
    # Step 4: Execute schema statements one by one
    # ------------------------------------------
    try:
        # Split SQL into individual statements
        statements = [s.strip() for s in schema_sql.split(';') if s.strip()]

        success_count = 0
        for i, stmt in enumerate(statements, 1):
            # Skip empty statements and pure comments
            clean = '\n'.join(
                line for line in stmt.split('\n')
                if line.strip() and not line.strip().startswith('--')
            ).strip()

            if not clean:
                continue

            try:
                cursor.execute(stmt)
                conn.commit()
                success_count += 1

                # Log meaningful operations
                first_line = clean.split('\n')[0][:80]
                print(f"   [+] [{success_count}] {first_line}")

            except mysql.connector.Error as e:
                print(f"   [!] Statement {i} warning: {e}")
                print(f"       -> {clean[:100]}...")
                conn.rollback()

        print(f"\n{'=' * 60}")
        print(f"  [OK] Migration complete! {success_count} statements executed.")
        print(f"  [DB] Database '{DATABASE_NAME}' is now synchronized.")
        print(f"{'=' * 60}")

    except Exception as e:
        print(f"\n[FATAL] ERROR during migration: {e}")
        conn.rollback()
        sys.exit(1)

    finally:
        cursor.close()
        conn.close()
        print("[DONE] Database connection closed.")


if __name__ == "__main__":
    run_migration()
```

## backend/database/migrate_gate.py
- **Description:** Source code and definitions for `backend/database/migrate_gate.py`.

```python
"""
Run once to create gate_attendance table and add card_id to students.
Usage: python backend/database/migrate_gate.py
       (run from the project root, i.e. mushref-system11-master/)
"""
import os, sys

try:
    import mysql.connector
except ImportError:
    os.system(f"{sys.executable} -m pip install mysql-connector-python")
    import mysql.connector

# Match the existing project's DB config (see models/attendance.py)
DB_CONFIG = {
    "host":     os.environ.get("DB_HOST",     "localhost"),
    "port":     int(os.environ.get("DB_PORT", 3306)),
    "user":     os.environ.get("DB_USER",     "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME",     "mushref_db"),
    "charset":  "utf8mb4",
}

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS gate_attendance (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    card_id      VARCHAR(50) NOT NULL,
    student_id   INT,
    student_name VARCHAR(100),
    entry_time   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    week_number  INT,
    day_name     VARCHAR(20),
    status       ENUM('valid', 'invalid') DEFAULT 'valid',
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE SET NULL
);
"""

# NOTE: students table uses full_name (not name) — match existing schema
ADD_CARD_COLUMN = """
ALTER TABLE students
    ADD COLUMN IF NOT EXISTS card_id VARCHAR(50) DEFAULT NULL,
    ADD UNIQUE INDEX IF NOT EXISTS idx_students_card_id (card_id);
"""

# Seed data: card_id → student full_name (matches students.full_name)
KNOWN_CARDS = [
    ("1816115419", "مازن وجيه عبد الله"),
    ("2538772696", "محمد احمد محمد الورداني"),
    ("1916560869", "عمر محمد احمد عبدالرحمن خلف"),
    ("2023424328", "مازن محمود زهران"),
    ("2014445896", "كريم محمود المغاوري عبدالرازق"),
    ("2136237019", "محمد احمد محمد عثمان امام"),
    ("2555954388", "يوسف محمود نصر السيد"),
]


def run():
    conn   = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("Creating gate_attendance table...")
    cursor.execute(CREATE_TABLE)

    print("Adding card_id column to students...")
    try:
        cursor.execute(ADD_CARD_COLUMN)
    except mysql.connector.Error as e:
        # Error 1060 = Duplicate column — safe to ignore
        if "1060" not in str(e):
            raise
        print("  card_id column already exists — skipping.")

    print("Linking card IDs to students by full_name...")
    linked = 0
    for card_id, full_name in KNOWN_CARDS:
        cursor.execute(
            "UPDATE students SET card_id = %s WHERE full_name = %s",
            (card_id, full_name)
        )
        if cursor.rowcount > 0:
            linked += 1

    conn.commit()
    cursor.close()
    conn.close()

    total = len(KNOWN_CARDS)
    print(f"[DONE] Gate migration complete - {linked}/{total} cards linked to students")


if __name__ == "__main__":
    run()
```

## backend/database/migrate_gate_violations.py
- **Description:** Source code and definitions for `backend/database/migrate_gate_violations.py`.

```python
import os, sys

try:
    import mysql.connector
except ImportError:
    os.system(f"{sys.executable} -m pip install mysql-connector-python")
    import mysql.connector

# Match the existing project's DB config
DB_CONFIG = {
    "host":     os.environ.get("DB_HOST",     "localhost"),
    "port":     int(os.environ.get("DB_PORT", 3306)),
    "user":     os.environ.get("DB_USER",     "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME",     "mushref_db"),
    "charset":  "utf8mb4",
}

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS gate_violations (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    student_id   INT,
    student_name VARCHAR(100),
    session_id   INT,
    attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE SET NULL
);
"""

def run():
    conn   = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("Creating gate_violations table...")
    cursor.execute(CREATE_TABLE)

    conn.commit()
    cursor.close()
    conn.close()

    print("[DONE] Gate violations migration complete")

if __name__ == "__main__":
    run()
```

## backend/database/migrate_grades.py
- **Description:** Source code and definitions for `backend/database/migrate_grades.py`.

```python
"""
Migration: Create grades table
Date: 2026-04-16
Author: System Audit
⚠️ Run once only — creates the grades table for the grading system.

Usage:
    cd backend
    python database/migrate_grades.py
"""
import mysql.connector
import os
import sys

# Add parent directory to path for config import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'port': int(os.environ.get('DB_PORT', 3306)),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'mushref_db')
}

CREATE_GRADES_TABLE = """
CREATE TABLE IF NOT EXISTS grades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    doctor_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    midterm DECIMAL(5,2) DEFAULT NULL,
    quiz1 DECIMAL(5,2) DEFAULT NULL,
    quiz2 DECIMAL(5,2) DEFAULT NULL,
    practical DECIMAL(5,2) DEFAULT NULL,
    final_exam DECIMAL(5,2) DEFAULT NULL,
    total DECIMAL(5,2) DEFAULT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_student_subject_doctor (student_id, subject_name, doctor_id),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
"""

def migrate():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        print("[+] Connected to database.")
        print("[+] Creating grades table...")

        cursor.execute(CREATE_GRADES_TABLE)
        conn.commit()

        print("[SUCCESS] Grades table created successfully!")

        # Verify
        cursor.execute("DESCRIBE grades")
        columns = cursor.fetchall()
        print(f"\n[INFO] Grades table has {len(columns)} columns:")
        for col in columns:
            print(f"  - {col[0]}: {col[1]}")

    except mysql.connector.Error as err:
        print(f"[-] Database Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    print("--- Mushref Grades Migration ---")
    migrate()
```

## backend/database/schema.sql
- **Description:** Source code and definitions for `backend/database/schema.sql`.

```sql
-- ==========================================
-- Mushref System — Database Schema
-- ==========================================
-- ⚠️ AUTO-EXECUTED by migrate_db.py
-- This file defines the COMPLETE database structure.
-- Running this will DROP and RECREATE all tables.
--
-- Tables:
--   1. users              — الدكاترة والمشرفين
--   2. students           — الطلاب (جدول منفصل)
--   3. subjects           — المواد الدراسية مربوطة بالدكتور
--   4. sessions           — جلسات/محاضرات الحضور
--   5. attendance_records  — سجلات الحضور (NFC scans)
--   6. schedule           — الجدول الأسبوعي للمحاضرات
--   7. password_resets    — طلبات استعادة كلمة المرور (OTP)
--   8. grades             — درجات الطلاب في المواد
--   9. attendance         — الحضور الأسبوعي اليدوي (أسبوع 1–14)
--
-- Last Updated: 2026-04-19
-- ==========================================

CREATE DATABASE IF NOT EXISTS mushref_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE mushref_db;

-- ==========================================
-- Drop tables in reverse FK dependency order
-- ==========================================
DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS grades;
DROP TABLE IF EXISTS password_resets;
DROP TABLE IF EXISTS attendance_records;
DROP TABLE IF EXISTS schedule;
DROP TABLE IF EXISTS sessions;
DROP TABLE IF EXISTS subjects;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS users;

-- ==========================================
-- Table: users
-- ==========================================
-- يحتوي على الدكاترة والمشرفين فقط
-- ⚠️ الطلاب في جدول students المنفصل
-- ⚠️ password_hash يحتوي على كلمة المرور المشفرة (werkzeug)
-- ⚠️ photo_url يُستخدم في dashboard.py والواجهة
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) DEFAULT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'doctor') NOT NULL DEFAULT 'doctor',
    photo_url VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: students
-- ==========================================
-- جدول الطلاب — منفصل عن users
-- ⚠️ student_uid = معرف بطاقة NFC الفريد
-- ⚠️ يُستخدم في: auth.py (login), nfc.py (scan), dashboard.py (CRUD)
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_uid VARCHAR(50) UNIQUE DEFAULT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    level VARCHAR(50) DEFAULT NULL,
    department VARCHAR(50) DEFAULT NULL,
    photo_url VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: subjects
-- ==========================================
-- المواد الدراسية مربوطة بالدكتور
-- ⚠️ يُستخدم في: dashboard.py (/me endpoint, session subjects)
CREATE TABLE subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    level VARCHAR(50) DEFAULT NULL,
    doctor_id INT NOT NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: sessions
-- ==========================================
-- كل جلسة/محاضرة يفتحها الدكتور لتسجيل الحضور
-- ⚠️ subject_name = اسم المادة (من subjects)
-- ⚠️ week_number = رقم الأسبوع (ISO week)
-- ⚠️ status: 'active' أو 'completed'
-- ⚠️ يُستخدم في: nfc.py (scan), dashboard.py (stats, reports, start/end)
CREATE TABLE sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    week_number INT DEFAULT 1,
    status ENUM('active', 'completed') DEFAULT 'active',
    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: attendance_records
-- ==========================================
-- سجل حضور كل طالب في كل جلسة
-- ⚠️ يُملأ تلقائياً عند مسح بطاقة NFC (nfc.py → record_attendance)
-- ⚠️ status: 'present' أو 'late'
-- ⚠️ UNIQUE KEY يمنع تسجيل نفس الطالب مرتين في نفس الجلسة
CREATE TABLE attendance_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    session_id INT NOT NULL,
    scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('present', 'late') DEFAULT 'present',
    UNIQUE KEY unique_student_session (student_id, session_id),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: schedule
-- ==========================================
-- الجدول الأسبوعي للمحاضرات والسكاشن
-- ⚠️ يُستخدم في: dashboard.py (schedule endpoint, student/schedule)
-- ⚠️ يُملأ عبر: scripts/migrate_real_schedule.py
-- ⚠️ doctor_id يمكن أن يكون NULL (للمعيدين بدون حساب)
CREATE TABLE schedule (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT NULL,
    doctor_name_text VARCHAR(150) DEFAULT NULL,
    subject VARCHAR(150) NOT NULL,
    group_name VARCHAR(50) DEFAULT NULL,
    day_of_week ENUM('saturday','sunday','monday','tuesday','wednesday','thursday','friday') NOT NULL,
    slot_number TINYINT DEFAULT 1,
    start_time TIME DEFAULT NULL,
    end_time TIME DEFAULT NULL,
    hall VARCHAR(100) DEFAULT NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: password_resets
-- ==========================================
-- طلبات استعادة كلمة المرور (OTP)
-- ⚠️ يدعم نوعين من الحسابات: users (دكاترة) و students
-- ⚠️ user_id أو student_id — واحد فقط يُعبأ لكل طلب
-- ⚠️ otp_hash يحتوي على الهاش (SHA-256) وليس OTP الأصلي
-- ⚠️ reset_token هو UUID يُستخدم مرة واحدة فقط
CREATE TABLE password_resets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT DEFAULT NULL,
    student_id INT DEFAULT NULL,
    otp_hash VARCHAR(255) NOT NULL,
    delivery_method ENUM('email','sms','whatsapp') NOT NULL DEFAULT 'email',
    expires_at TIMESTAMP NOT NULL,
    attempts INT DEFAULT 0,
    used BOOLEAN DEFAULT FALSE,
    reset_token VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: grade_components
-- ==========================================
-- أعمدة التقييم الديناميكية التي يحددها الدكتور لكل مادة
CREATE TABLE grade_components (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    doctor_id INT NOT NULL,
    component_name VARCHAR(100) NOT NULL,
    max_score DECIMAL(5,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_subject_component_doctor (subject_name, component_name, doctor_id),
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: student_grades
-- ==========================================
-- درجات الطلاب الفعلية في مكونات التقييم
CREATE TABLE student_grades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    component_id INT NOT NULL,
    score DECIMAL(5,2) NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_student_component (student_id, component_id),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (component_id) REFERENCES grade_components(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ==========================================
-- Table: attendance
-- ==========================================
-- الحضور الأسبوعي اليدوي — يُديره الدكتور لكل طالب لكل مادة
-- ⚠️ منفصل عن attendance_records (سجل NFC التلقائي)
-- ⚠️ week_number: رقم الأسبوع الأكاديمي (1–14)
-- ⚠️ status: 'present' أو 'absent' أو 'cancelled'
-- ⚠️ UNIQUE KEY يمنع تكرار نفس الطالب في نفس المادة لنفس الأسبوع لنفس الدكتور
CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    doctor_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    week_number TINYINT NOT NULL CHECK (week_number BETWEEN 1 AND 14),
    status ENUM('present', 'absent', 'cancelled') NOT NULL DEFAULT 'absent',
    note TEXT DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY unique_student_subject_week_doctor (student_id, subject_name, week_number, doctor_id),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

## backend/migrate_to_firebase.py
- **Description:** Source code and definitions for `backend/migrate_to_firebase.py`.

```python
import firebase_admin
from firebase_admin import credentials, firestore

service_account = {
    "type": "service_account",
    "project_id": "musherf-e372a",
    "private_key_id": "5aad1da5b82b1e6d4dbb4f7abdd793fc5be0cfcc",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCsAwDISYCuKeKt\nGL/sLqWqaobi6HXygneZyEgiYKTxTzU/4vUbyrmTv7AjNN9Vbvmt3LAQuSOOoTZi\nrP+4rovSZZ1cFXjsn+FeZUKJMQOsu9lz+aDoS70UW/SRrnkDNDiVcarYEOqdSOG9\nSq7e2+7Cb6vT5CGvJEdQjDfDvfbsV0HbLkBTUWIDXde8BK8CWY1h/EVjUyhS+9D4\nqYVo4AwANArjEzvXGtgtgN2OjbhwY4KDvTa2kAU4O1xlPCQJ3wyjvFXUlZZY8iFx\nNTIawLfoEWimpKpP9xJzEDpDIF/jdA6+NrB0tSVSECTvNrhx7CQ6Ap2vD9zZaYVT\nf3WZsyJtAgMBAAECggEAASwa0yGlp4F7b34oXMA2iyw+dSsce3Wpsnl6grzsIpxs\naL8PvAzC+HwtpJtMDoFiwel3buWfY1xrpjNnld/dQ0e/x6chDW5kojmcjKnLMXGA\ncxf9svbcY6AMWuMO8qnU3Qq4btgRhMd0/diEKJiWroOBm3TMreDeScRENILYL4vj\n2kgrnKiL+8MNxDRyArDPVoct9Eg5Ae5+Pcs6p+3SF0qFIsth5MhqEB9miJJlKfgP\n6tXF2rnJ3z061TjScMBcxcuzTNy7QpfZvKicTMRefP3yrPb5sAnHFU+cRSAYTao6\nSxJxQiFw8a6eKJ4zTfPln7sM22/j5q3P39JRcVAmEQKBgQDjCv/WH0/T9qRWKzHh\nwT4L+8BdST3aXj6NInfwbNunlNQnERYlExnjEZZjaeqG8NjMX71Z1WzfiZuv31zr\ngrS4M6QhfY/0bwlNrmlSUrHO2TbQ+2nYCpizczl0njEPpu2LIoUaWlRIVlJawayg\nomUnCOnm9dCgUnJHZJFzBNr5sQKBgQDB8zjmtC6fjLSZwVWIhc2jf/tJzO0S0HpH\nhhAvU57PLk7fGAECtuM6cM3a+c7vg77mWGMTlkMJTaYLw+OOhW25OnZ4NxkD4cLP\nJypq9OgvHrsIfj/wtL0RoMCM3sIpQ6r23jcFsYXR4Rn/64zSJg4XEB4zHJnm7O+s\nZi9gmKFnfQKBgQDfNwEv0rj4+5O14+G2wfXuciQ9krRs7BszRqAEkAGkUH4DqpjK\n+myJAdGJC6i34jJDPB09JMdVPkUCM+d245opPxwukPPmrQPIi6CgfwyxAH0UGRmG\nfWSDiNUEAkLZ0JPaJqYVspkKRVPSRnchtoccSXcsyp/B/0y7Q/R70Fo5AQKBgGa0\ntxAsoHfrGgRGBlZqjNAlSNv3AiAxeF+B1fZJ8NJD8o5fdsGKOeBLtidcnEHn4WK3\nsZfAvbUigmi+jjV94PHyzKOygbO1jOUIF4VWNdImEuNXf+Kmw2yfVPgESotxgwqB\n+F8yd+wBqTQF96edcV6zMVrdrX5FQFJqNnKPwQE9AoGBAIEqaxNk0RUBteP20nYx\nxF4TC4u7EV5/EaS40JvIzatD1iE3BoWdaZDnC5AeEtqTxcMhUgu5Dq6m++uXxO5k\n3LMHokQvm6uq4f7q1B7yqQdoeUpfnStXOwbr+UmhC4J0WBcZuqvd+rec4LVHWHU5\nriZMM92aQ77WLVqiR5FlFBhl\n-----END PRIVATE KEY-----\n",
    "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
    "client_id": "101285955398058967152",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}

cred = credentials.Certificate(service_account)
firebase_admin.initialize_app(cred)
db = firestore.client()

students = [
    {"student_uid": "1816115419", "full_name": "مازن وجيه عبد الله",            "card_id": "29212024100622", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "1916560869", "full_name": "عمر محمد احمد عبدالرحمن خلف",  "card_id": "29212024100606", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2014445896", "full_name": "كريم محمود المغاوري عبدالرازق", "card_id": "29212024100617", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2023424328", "full_name": "مازن محمود زهران",              "card_id": "29212024100621", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2136237019", "full_name": "محمد احمد محمد عثمان امام",    "card_id": "29212024100639", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2538772696", "full_name": "محمد احمد محمد الورداني",      "card_id": "29212024100628", "department": "الفرقة الثانية", "level": 2},
    {"student_uid": "2555954388", "full_name": "يوسف محمود نصر السيد",         "card_id": "29212024100732", "department": "الفرقة الثانية", "level": 2},
]

users = [
    {"id": "1", "username": "doctor1",        "email": "doctor@znu.edu.eg",            "role": "doctor", "full_name": "محمد أحمد"},
    {"id": "2", "username": "islam.samy",     "email": "islam.samy@ai.znu.edu.eg",     "role": "doctor", "full_name": "اسلام سامي"},
    {"id": "3", "username": "ihab.rushdy",    "email": "ihab.rushdy@ai.znu.edu.eg",    "role": "doctor", "full_name": "إيهاب رشدي"},
    {"id": "4", "username": "may.abdelstar",  "email": "may.abdelstar@ai.znu.edu.eg",  "role": "doctor", "full_name": "مي عبدالستار"},
    {"id": "5", "username": "osama.sheta",    "email": "osama.sheta@ai.znu.edu.eg",    "role": "doctor", "full_name": "اسامة شتا"},
    {"id": "6", "username": "marwa.abdallah", "email": "marwa.abdallah@ai.znu.edu.eg", "role": "doctor", "full_name": "مروة عبدالله"},
]

subjects = [
    {"id": "1", "subject_name": "software engineering",                 "doctor_id": "1", "level": 2},
    {"id": "2", "subject_name": "Digital Marketing",                    "doctor_id": "2", "level": 2},
    {"id": "3", "subject_name": "Networks",                             "doctor_id": "2", "level": 3},
    {"id": "4", "subject_name": "Introduction Artificial intelligence", "doctor_id": "3", "level": 4},
    {"id": "5", "subject_name": "Data Science",                        "doctor_id": "4", "level": 5},
    {"id": "6", "subject_name": "Algorithm",                           "doctor_id": "5", "level": 2},
]

def upload_collection(collection_name, data, id_field):
    print(f"\n📤 Uploading {collection_name}...")
    for doc in data:
        doc_id = str(doc[id_field])
        db.collection(collection_name).document(doc_id).set(doc)
        print(f"  ✅ {doc_id} - {doc.get('full_name', doc.get('subject_name', ''))}")
    print(f"  Done! {len(data)} records.")

upload_collection('students', students, 'student_uid')
upload_collection('users',    users,    'id')
upload_collection('subjects', subjects, 'id')

print("\n🎉 Migration complete!")
print("  ✅ 7 students")
print("  ✅ 6 users")
print("  ✅ 6 subjects")
```

## backend/models/__init__.py
- **Description:** Source code and definitions for `backend/models/__init__.py`.

```python

```

## backend/models/ai_engine.py
- **Description:** Source code and definitions for `backend/models/ai_engine.py`.

```python
import math

class DecisionTreeRiskEngine:
    """
    A heuristic decision tree engine that evaluates academic risk
    based on expert rules before transitioning to a full ML model.
    """
    def __init__(self):
        # Base weights for general behavior
        self.absence_weight = 40.0
        self.late_weight = 10.0
        
        # Penalties for early warning signs
        self.consecutive_absence_penalty = 15.0  # Per consecutive absence > 1
        self.recent_absence_penalty = 10.0       # Penalty if absent in recent weeks
        
    def evaluate_risk(self, student_stats):
        """
        Evaluates risk score (0-100) based on multiple dimensions.
        """
        total = student_stats.get('total_sessions', 0)
        if total == 0:
            return 0.0, "لا توجد جلسات كافية للتقييم"
            
        absences = student_stats.get('absences', 0)
        lates = student_stats.get('lates', 0)
        max_streak = student_stats.get('max_streak', 0)
        recent_absences = student_stats.get('recent_absences', 0)
        
        absence_ratio = absences / total
        late_ratio = lates / total
        
        # 1. Base Score calculation
        base_risk = (absence_ratio * self.absence_weight) + (late_ratio * self.late_weight)
        
        # 2. Heuristic Penalties (The Decision Tree Rules)
        streak_penalty = max(0, max_streak - 1) * self.consecutive_absence_penalty
        recency_penalty = recent_absences * self.recent_absence_penalty
        
        # Total Risk
        total_risk = base_risk + streak_penalty + recency_penalty
        
        # Cap at 99% (100% means actual failure/deprivation)
        final_risk_pct = min(99.0, round(total_risk))
        
        # Determine logical reason
        reasons = []
        if max_streak >= 3:
            reasons.append(f"غياب متتالي خطير ({max_streak} أسابيع)")
        if absence_ratio >= 0.25:
            reasons.append("تجاوز الحد الأقصى لنسبة الغياب")
        if recent_absences > 0:
            reasons.append("غياب ملحوظ في الأسابيع الأخيرة")
            
        reason_msg = " و ".join(reasons) if reasons else "تراجع عام في الحضور"
        
        return final_risk_pct, reason_msg

class MetricsEvaluator:
    """
    Evaluates the performance of the AI Engine's predictions
    against actual end-of-semester outcomes (Ground Truth).
    """
    @staticmethod
    def calculate_metrics(predictions, ground_truths):
        """
        predictions: list of booleans (True if engine flagged as At Risk)
        ground_truths: list of booleans (True if student actually failed/deprived)
        """
        tp = sum(1 for p, t in zip(predictions, ground_truths) if p and t)
        fp = sum(1 for p, t in zip(predictions, ground_truths) if p and not t)
        fn = sum(1 for p, t in zip(predictions, ground_truths) if not p and t)
        tn = sum(1 for p, t in zip(predictions, ground_truths) if not p and not t)
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return {
            "precision": round(precision * 100, 2), # % of alerts that were actually real
            "recall": round(recall * 100, 2),       # % of failing students caught by the engine
            "f1_score": round(f1_score * 100, 2)    # Harmonic mean
        }

def generate_insights(students):
    engine = DecisionTreeRiskEngine()
    insights = []
    
    for s in students:
        # Avoid division by zero
        if s.get('total_sessions', 0) == 0:
            continue
            
        risk_pct, reason = engine.evaluate_risk(s)
        
        if risk_pct >= 85:
            insights.append({
                "student": s['name'],
                "risk": risk_pct,
                "level": "critical",
                "message": f"احتمالية حرمان خطيرة جداً ({risk_pct}%). السبب: {reason}. يُنصح بالتدخل الفوري."
            })
        elif risk_pct >= 60:
            insights.append({
                "student": s['name'],
                "risk": risk_pct,
                "level": "warning",
                "message": f"الطالب معرض للخطر ({risk_pct}%). السبب: {reason}."
            })
            
    # Sort insights by highest risk first
    insights.sort(key=lambda x: x['risk'], reverse=True)
    
    return insights
```

## backend/models/attendance.py
- **Description:** Source code and definitions for `backend/models/attendance.py`.

```python
"""
==========================================
Mushref System -- Attendance Model (Firebase)
==========================================
"""

import logging
from config import db
from google.cloud.firestore_v1 import FieldFilter
import time
import threading

logger = logging.getLogger(__name__)

# Caching for ultra-low latency & concurrency control
NFC_DEBOUNCE_CACHE = {}
SESSION_CACHE = {}
scan_lock = threading.Lock()

def get_db():
    """Returns Firestore client — للتوافق مع الكود القديم"""
    return db


def record_attendance(nfc_uid, session_id):
    from config import Config
    _test_mode = getattr(Config, 'TEST_MODE', False)
    
    now_ts = time.time()
    cache_key = (str(nfc_uid), str(session_id))
    
    # 1. Ultra-low Latency Debounce & Concurrency Lock
    with scan_lock:
        last_scan = NFC_DEBOUNCE_CACHE.get(cache_key, 0)
        if now_ts - last_scan < 4.0: # 4 seconds debounce
            return {
                "success": False,
                "message": "تم التقاط الكارت، يرجى الانتظار لحظات...",
                "duplicate": True,
                "student_name": None,
                "student_photo": None,
                "http_status": 429
            }
        NFC_DEBOUNCE_CACHE[cache_key] = now_ts

    if _test_mode:
        logger.warning(f"[TEST_MODE] Duplicate checks DISABLED | NFC: {nfc_uid}")

    try:
        students = db.collection('students')\
                     .where(filter=FieldFilter('nfc_card_id_2', '==', nfc_uid))\
                     .limit(1).stream()
        student_list = list(students)

        if not student_list:
            return {
                "success": False,
                "message": "البطاقة غير مسجلة في النظام",
                "student_name": None,
                "student_photo": None
            }

        student_doc = student_list[0]
        student = student_doc.to_dict()
        student_id = student_doc.id

        from utils.gate_helpers import check_gate_today
        if not check_gate_today(student_id):
            db.collection('gate_violations').add({
                "student_id": student_id,
                "student_name": student.get("full_name"),
                "session_id": session_id
            })
            return {
                "success": False,
                "error": "gate_not_passed",
                "message": "لم تقم بالمرور على بوابة الجامعة اليوم",
                "student_name": student.get("full_name"),
                "student_photo": None,
                "http_status": 403
            }

        session = None
        with scan_lock:
            cached_sess = SESSION_CACHE.get(str(session_id))
            if cached_sess and (now_ts - cached_sess['time']) < 300: # 5 mins TTL
                session = cached_sess['data']
        
        if not session:
            session_doc = db.collection('sessions').document(str(session_id)).get()
            if not session_doc.exists:
                return {
                    "success": False,
                    "message": "الجلسة غير موجودة",
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
            session = session_doc.to_dict()
            with scan_lock:
                SESSION_CACHE[str(session_id)] = {"data": session, "time": now_ts}

        if session.get("status") != "active":
            return {
                "success": False,
                "message": "الجلسة منتهية — لا يمكن تسجيل الحضور",
                "student_name": student.get("full_name"),
                "student_photo": None
            }

        if not _test_mode:
            existing = db.collection('attendance_records')\
                         .where(filter=FieldFilter('student_id', '==', student_id))\
                         .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                         .limit(1).stream()
            if list(existing):
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره مسبقاً في هذه الجلسة",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
        else:
            old = db.collection('attendance_records')\
                    .where(filter=FieldFilter('student_id', '==', student_id))\
                    .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                    .stream()
            for doc in old:
                doc.reference.delete()

        if not _test_mode:
            week_existing = db.collection('attendance_records')\
                              .where(filter=FieldFilter('student_id', '==', student_id))\
                              .where(filter=FieldFilter('subject_name', '==', session.get('subject_name')))\
                              .where(filter=FieldFilter('week_number', '==', session.get('week_number')))\
                              .limit(1).stream()
            if list(week_existing):
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره في مادة «{session['subject_name']}» هذا الأسبوع",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }

        from datetime import datetime
        db.collection('attendance_records').add({
            "student_id": student_id,
            "session_id": str(session_id),
            "subject_name": session.get("subject_name"),
            "week_number": session.get("week_number"),
            "status": "present",
            "scanned_at": datetime.utcnow().isoformat()
        })

        logger.info(f"[ATTENDANCE] {student['full_name']} -> session {session_id}")

        return {
            "success": True,
            "message": f"تم تسجيل حضور {student['full_name']}",
            "student_name": student.get("full_name"),
            "student_photo": None
        }

    except Exception as e:
        logger.error(f"[ATTENDANCE ERROR] {e}")
        return {
            "success": False,
            "message": "حدث خطأ أثناء تسجيل الحضور",
            "student_name": None,
            "student_photo": None
        }
```

## backend/models/dashboard.py
- **Description:** Source code and definitions for `backend/models/dashboard.py`.

```python
"""
==========================================
Mushref System — Dashboard Routes (Firebase)
==========================================
"""

from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from werkzeug.utils import secure_filename
from config import db
import time
import os
import logging
from datetime import date, datetime, timedelta
from collections import defaultdict
from google.cloud.firestore_v1 import FieldFilter

logger = logging.getLogger(__name__)
dashboard_bp = Blueprint("dashboard", __name__)


def _get_current_academic_week():
    try:
        from config import Config
        semester_start = getattr(Config, "SEMESTER_START_DATE", None)
        if semester_start:
            if isinstance(semester_start, str):
                semester_start = datetime.strptime(semester_start, "%Y-%m-%d").date()
            delta = (date.today() - semester_start).days
            return max(1, min(14, delta // 7 + 1))
    except Exception:
        pass
    iso_week = date.today().isocalendar()[1]
    return max(1, min(14, iso_week % 14 or 14))


def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]


def _get_user_doc(user_id, claims):
    """Get user document from correct collection based on role."""
    role = claims.get("role", "student")
    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
        if doc.exists:
            return doc
    else:
        doc = db.collection('students').document(str(user_id)).get()
        if doc.exists:
            return doc
    return None


# ==============================
# GET /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    role = claims.get("role", "student")

    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
    else:
        doc = db.collection('students').document(str(user_id)).get()

    if not doc or not doc.exists:
        return jsonify({"msg": "مش لاقيه"}), 404

    user = doc.to_dict()
    user["name"] = user.pop("full_name", "") or ""
    user["id"] = doc.id

    if role in ("doctor", "admin"):
        subs = _get_all_docs('subjects', [('doctor_id', '==', user_id)])
        user["subjects"] = [
            {"name": s["subject_name"],
             "display": f"{s['subject_name']} — {s.get('level','')}" if s.get("level") else s["subject_name"]}
            for s in subs
        ]
    else:
        user["subjects"] = []

    return jsonify(user)


# ==============================
# PUT /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["PUT"])
@jwt_required()
def update_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    role = claims.get("role", "student")
    col = 'doctors' if role in ("doctor", "admin") else 'students'
    db.collection(col).document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/stats
# ==============================
@dashboard_bp.route("/stats", methods=["GET"])
@jwt_required()
def get_stats():
    try:
        current_user_id = get_jwt_identity()
        today_str = date.today().isoformat()

        total_students = len(_get_all_docs('students'))

        today_sessions = _get_all_docs('sessions', [
            ('doctor_id', '==', current_user_id),
            ('status', '==', 'active')
        ])
        session_ids_today = [s['_id'] for s in today_sessions if s.get('start_time', '').startswith(today_str)]

        present_set = set()
        for sid in session_ids_today:
            recs = _get_all_docs('attendance_records', [('session_id', '==', sid)])
            for r in recs:
                present_set.add(r.get('student_id'))

        present = len(present_set)
        absent = max(0, total_students - present)
        sessions_today = len(session_ids_today)

        return jsonify({
            "total_students": total_students,
            "present_today": present,
            "absent_today": absent,
            "sessions_today": sessions_today
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ==============================
# GET /dashboard/doctor/stats
# ==============================
@dashboard_bp.route("/doctor/stats", methods=["GET"])
@jwt_required()
def get_doctor_stats():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_att = _get_all_docs('attendance', filters)

    student_records = defaultdict(list)
    for r in all_att:
        student_records[r['student_id']].append(r)

    student_rates = []
    at_risk_set = set()
    for student_id, records in student_records.items():
        effective = sum(1 for r in records if r.get('status') in ('present', 'absent'))
        present = sum(1 for r in records if r.get('status') == 'present')
        if effective > 0:
            student_rates.append((present / effective) * 100)
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                if streak >= 3:
                    at_risk_set.add(student_id)
                    break
            elif rec.get('status') != 'cancelled':
                streak = 0

    total_students = len(student_rates)
    avg_attendance_rate = round(sum(student_rates) / total_students, 1) if total_students else 0
    at_risk_students = len(at_risk_set)

    enrolled_students = None
    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs:
            level = sub_docs[0].get('level')
            if level:
                enrolled_students = len(_get_all_docs('students', [('level', '==', level)]))

    monday = date.today() - timedelta(days=date.today().weekday())
    friday = monday + timedelta(days=4)
    monday_str = monday.isoformat()
    friday_str = friday.isoformat()

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))
    all_sessions = _get_all_docs('sessions', sessions_filters)

    weekly_set = set()
    for s in all_sessions:
        start = s.get('start_time', '')
        if start and monday_str <= start[:10] <= friday_str:
            recs = _get_all_docs('attendance_records', [('session_id', '==', s['_id'])])
            for r in recs:
                if r.get('status') in ('present', 'late'):
                    weekly_set.add(r.get('student_id'))

    return jsonify({
        "total_students": total_students,
        "avg_attendance_rate": avg_attendance_rate,
        "at_risk_students": at_risk_students,
        "enrolled_students": enrolled_students,
        "weekly_present": len(weekly_set),
        "current_week": _get_current_academic_week(),
    })


# ==============================
# GET /dashboard/doctor/at-risk-list
# ==============================
@dashboard_bp.route("/doctor/at-risk-list", methods=["GET"])
@jwt_required()
def get_at_risk_list():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_records = _get_all_docs('attendance', filters)

    students_map = {s['_id']: s for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_records:
        if r.get('status') in ('present', 'absent'):
            grouped[(r['student_id'], r['subject_name'])].append(r)

    at_risk_list = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = max_streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        if max_streak >= 3:
            student = students_map.get(str(student_id), {})
            at_risk_list.append({
                "student_id": student_id,
                "name": student.get("full_name", ""),
                "level": student.get("level", ""),
                "streak": max_streak,
                "subject": subject_name
            })

    at_risk_list.sort(key=lambda x: x["streak"], reverse=True)
    return jsonify({"success": True, "data": at_risk_list})


# ==============================
# GET /dashboard/weekly
# ==============================
@dashboard_bp.route("/weekly", methods=["GET"])
@jwt_required()
def get_weekly():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_att = _get_all_docs('attendance', filters)

    week_map = {i: {"present": 0, "absent": 0} for i in range(1, 15)}
    seen = set()

    for r in all_att:
        w = r.get('week_number')
        if not w or not (1 <= w <= 14):
            continue
        key = (r.get('student_id'), w)
        if key in seen:
            continue
        seen.add(key)
        if r.get('status') in ('present', 'late'):
            week_map[w]['present'] += 1
        elif r.get('status') == 'absent':
            week_map[w]['absent'] += 1

    labels, present_data, absent_data = [], [], []
    for i in range(1, 15):
        labels.append(f"الأسبوع {i}")
        present_data.append(week_map[i]['present'])
        absent_data.append(week_map[i]['absent'])

    return jsonify({"labels": labels, "present": present_data, "absent": absent_data})


# ==============================
# GET /dashboard/absent-today
# ==============================
@dashboard_bp.route("/absent-today", methods=["GET"])
@jwt_required()
def get_absent_today():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    all_students = _get_all_docs('students')

    today_sessions = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('start_time', '')[:10] == today_str
    ]
    present_ids = set()
    for s in today_sessions:
        for r in _get_all_docs('attendance_records', [('session_id', '==', s['_id'])]):
            present_ids.add(r.get('student_id'))

    absent_list = [
        {"id": s['_id'], "name": s.get('full_name', ''), "email": s.get('email', '')}
        for s in all_students
        if s['_id'] not in present_ids
    ][:20]

    sessions_sorted = sorted(
        _get_all_docs('sessions', [('doctor_id', '==', current_user_id)]),
        key=lambda x: x.get('start_time', ''), reverse=True
    )
    recent_subject = sessions_sorted[0].get('subject_name', '') if sessions_sorted else ''
    subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]

    return jsonify({"students": absent_list, "recent_subject": recent_subject, "subjects": subjects})


# ==============================
# POST /dashboard/notifications/send
# ==============================
@dashboard_bp.route("/notifications/send", methods=["POST"])
@jwt_required()
def send_notifications():
    data = request.get_json()
    student_ids = data.get("student_ids", [])
    subject = data.get("subject", "إشعار غياب")
    body = data.get("body", "")

    if not student_ids:
        return jsonify({"success": False, "message": "لم يتم تحديد أي طالب"}), 400

    students = []
    for sid in student_ids:
        doc = db.collection('students').document(str(sid)).get()
        if doc.exists:
            s = doc.to_dict()
            if s.get('email'):
                students.append({"name": s.get('full_name', ''), "email": s['email']})

    if not students:
        return jsonify({"success": False, "message": "الطلاب المحددين ليس لديهم بريد إلكتروني"}), 400

    from config import Config
    import smtplib
    from email.mime.text import MIMEText
    from email.header import Header

    success_count = 0

    if not Config.EMAIL_HOST or not Config.EMAIL_USER:
        time.sleep(1)
        success_count = len(students)
    else:
        try:
            server = smtplib.SMTP(Config.EMAIL_HOST, Config.EMAIL_PORT, timeout=15)
            server.starttls()
            server.login(Config.EMAIL_USER, Config.EMAIL_PASSWORD)
            for st in students:
                try:
                    personalized_body = body.replace("[اسم الطالب]", st['name'])
                    msg = MIMEText(personalized_body, 'plain', 'utf-8')
                    msg['Subject'] = Header(subject, 'utf-8')
                    msg['From'] = Config.EMAIL_USER
                    msg['To'] = st['email']
                    server.send_message(msg)
                    success_count += 1
                except Exception:
                    pass
            server.quit()
        except Exception as e:
            return jsonify({"success": False, "message": f"خطأ في الاتصال بالبريد: {str(e)}"}), 500

    return jsonify({"success": True, "message": f"تم إرسال الإشعار لـ {success_count} طالب بنجاح"})


# ==============================
# GET /dashboard/live-attendance
# ==============================
@dashboard_bp.route("/live-attendance", methods=["GET"])
@jwt_required()
def get_live_attendance():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    monday = date.today() - timedelta(days=date.today().weekday())
    friday = monday + timedelta(days=4)
    monday_str = monday.isoformat()
    friday_str = friday.isoformat()

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))

    sessions = [
        s for s in _get_all_docs('sessions', sessions_filters)
        if monday_str <= s.get('start_time', '')[:10] <= friday_str
    ]

    records = []
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    for session in sessions:
        att_recs = _get_all_docs('attendance_records', [('session_id', '==', session['_id'])])
        for r in att_recs:
            if r.get('status') in ('present', 'late'):
                student = students_map.get(str(r.get('student_id')), {})
                scanned = r.get('scanned_at', '')
                time_str = scanned[11:16] if len(scanned) >= 16 else ''
                records.append({
                    "student_name": student.get('full_name', ''),
                    "photo_url": None,
                    "subject": session.get('subject_name', ''),
                    "time": time_str,
                    "status": "present"
                })

    records.sort(key=lambda x: x['time'], reverse=True)
    return jsonify(records[:100])


# ==============================
# GET /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["GET"])
@jwt_required()
def get_students():
    current_user_id = get_jwt_identity()
    search = request.args.get("search", "").lower()

    all_students = _get_all_docs('students')
    if search:
        all_students = [s for s in all_students
                        if search in s.get('full_name', '').lower()
                        or search in s.get('email', '').lower()]

    total_sessions = len(_get_all_docs('sessions', [('doctor_id', '==', current_user_id)]))

    result = []
    for st in all_students:
        attended = len(_get_all_docs('attendance_records', [
            ('student_id', '==', st['_id']),
            ('status', 'in', ['present', 'late'])
        ]))
        absences = max(0, total_sessions - attended)
        pct = round(attended / total_sessions * 100, 1) if total_sessions > 0 else 0
        result.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "email": st.get('email', ''),
            "nfc_uid": st.get('student_uid') or st.get('card_id') or st.get('nfc_card_id'),
            "photo_url": None,
            "total_sessions": total_sessions,
            "attended_count": attended,
            "absences": absences,
            "attendance_pct": pct,
            "at_risk": pct < 75 if total_sessions > 0 else False
        })

    result.sort(key=lambda x: x['name'])
    return jsonify(result)


# ==============================
# GET /dashboard/students/summary
# ==============================
@dashboard_bp.route("/students/summary", methods=["GET"])
@jwt_required()
def get_students_summary():
    total = len(_get_all_docs('students'))
    total_sessions = len(_get_all_docs('sessions'))
    total_records = len(_get_all_docs('attendance_records'))

    cutoff = (datetime.utcnow() - timedelta(days=7)).isoformat()
    active_docs = db.collection('attendance_records')\
                    .where(filter=FieldFilter('scanned_at', '>=', cutoff))\
                    .stream()
    active_students = len(set(doc.to_dict().get('student_id') for doc in active_docs))

    max_possible = total_sessions * total if total_sessions > 0 and total > 0 else 1
    attendance_pct = round(total_records / max_possible * 100, 1)

    at_risk = 0
    if total_sessions > 0:
        all_att_records = _get_all_docs('attendance_records')
        att_by_student = {}
        for r in all_att_records:
            sid = r.get('student_id')
            att_by_student[sid] = att_by_student.get(sid, 0) + 1
        for st in _get_all_docs('students'):
            attended = att_by_student.get(st['_id'], 0)
            if attended < total_sessions * 0.75:
                at_risk += 1

    return jsonify({
        "total": total,
        "active": active_students,
        "attendance_pct": attendance_pct,
        "at_risk": at_risk
    })


# ==============================
# POST /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["POST"])
@jwt_required()
def add_student():
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "123")
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    existing = list(db.collection('students').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if existing:
        return jsonify({"success": False, "message": "البريد مسجّل مسبقاً"}), 409

    from werkzeug.security import generate_password_hash
    new_doc = db.collection('students').add({
        "full_name": name,
        "email": email,
        "password_hash": generate_password_hash(password),
        "student_uid": nfc_uid,
        "card_id": nfc_uid,
        "nfc_card_id": nfc_uid
    })
    return jsonify({"success": True, "id": new_doc[1].id, "message": "تم إضافة الطالب بنجاح"})


# ==============================
# PUT /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["PUT"])
@jwt_required()
def edit_student(sid):
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    try:
        db.collection('students').document(str(sid)).update({
            "full_name": name,
            "email": email,
            "student_uid": nfc_uid,
            "card_id": nfc_uid,
            "nfc_card_id": nfc_uid
        })
    except Exception as e:
        logger.error(f"[EDIT STUDENT ERROR] {e}")
        return jsonify({"success": False, "message": "حدث خطأ أثناء التحديث"}), 500
    return jsonify({"success": True, "message": "تم تحديث بيانات الطالب"})


# ==============================
# DELETE /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["DELETE"])
@jwt_required()
def delete_student_api(sid):
    recs = db.collection('attendance_records')\
             .where(filter=FieldFilter('student_id', '==', str(sid))).stream()
    for r in recs:
        r.reference.delete()

    doc_ref = db.collection('students').document(str(sid))
    if not doc_ref.get().exists:
        return jsonify({"success": False, "message": "الطالب غير موجود"}), 404

    doc_ref.delete()
    return jsonify({"success": True, "message": "تم حذف الطالب"})


# ==============================
# GET /dashboard/student/me
# ==============================
@dashboard_bp.route("/student/me", methods=["GET"])
@jwt_required()
def get_my_data():
    user_id = get_jwt_identity()
    claims = get_jwt()
    account_type = claims.get("account_type", "student")

    if account_type == "student":
        doc = db.collection('students').document(str(user_id)).get()
    else:
        doc = db.collection('doctors').document(str(user_id)).get()

    if not doc.exists:
        return jsonify({"success": False, "message": "مش لاقيه"}), 404

    user = doc.to_dict()
    user_data = {
        "id": doc.id,
        "name": user.get("full_name", ""),
        "email": user.get("email", ""),
        "nfc_uid": user.get("student_uid") or user.get("card_id") or user.get("nfc_card_id"),
        "photo_url": None
    }

    all_sessions = _get_all_docs('sessions')
    total = len(all_sessions)
    present_recs = _get_all_docs('attendance_records', [
        ('student_id', '==', user_id),
        ('status', 'in', ['present', 'late'])
    ])
    attended = len(present_recs)

    subjects_list = []
    subjects_docs = _get_all_docs('subjects')
    for sub in subjects_docs:
        sub_sessions = [s for s in all_sessions if s.get('subject_name') == sub['subject_name']]
        sub_total = len(sub_sessions)
        sub_ids = [s['_id'] for s in sub_sessions]
        sub_attended = sum(
            1 for r in _get_all_docs('attendance_records', [('student_id', '==', user_id)])
            if r.get('session_id') in sub_ids and r.get('status') in ('present', 'late')
        )
        subjects_list.append({
            "subject": sub['subject_name'],
            "total": sub_total,
            "attended": sub_attended
        })

    log_recs = sorted(
        _get_all_docs('attendance_records', [('student_id', '==', user_id)]),
        key=lambda r: r.get('scanned_at', ''), reverse=True
    )[:20]

    sessions_map = {s['_id']: s for s in all_sessions}
    log = []
    for r in log_recs:
        session = sessions_map.get(r.get('session_id'), {})
        log.append({
            "date": r.get('scanned_at', '')[:10],
            "subject": session.get('subject_name', ''),
            "status": r.get('status', '')
        })

    return jsonify({
        "user": user_data,
        "stats": {
            "total_sessions": total,
            "attended": attended,
            "attendance_rate": round(attended / total * 100, 1) if total > 0 else 0
        },
        "subjects": subjects_list,
        "log": log
    })


# ==============================
# POST /dashboard/student/me/photo
# ==============================
@dashboard_bp.route("/student/me/photo", methods=["POST"])
@jwt_required()
def upload_student_photo():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الإجراء مخصص للطلاب فقط"}), 403

    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"student_{user_id}_{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    db.collection('students').document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/schedule
# ==============================
@dashboard_bp.route("/schedule", methods=["GET"])
@jwt_required()
def get_schedule():
    try:
        schedule_docs = _get_all_docs('schedule')
    except Exception:
        return jsonify({})

    if not schedule_docs:
        return jsonify({})

    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    total_students = len(_get_all_docs('students'))

    day_ar = {
        'saturday': 'السبت', 'sunday': 'الأحد', 'monday': 'الإثنين',
        'tuesday': 'الثلاثاء', 'wednesday': 'الأربعاء',
        'thursday': 'الخميس', 'friday': 'الجمعة'
    }
    day_order = ['saturday', 'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday']

    result = {}
    for r in sorted(schedule_docs, key=lambda x: (
        day_order.index(x.get('day_of_week', 'saturday')) if x.get('day_of_week') in day_order else 99,
        x.get('slot_number', 1)
    )):
        day_key = r.get("day_of_week", "")
        day_name = day_ar.get(day_key, day_key)
        if day_name not in result:
            result[day_name] = []

        doctor_id = r.get("doctor_id")
        doctor = doctors_map.get(str(doctor_id), {}) if doctor_id else {}
        doctor_name = r.get("doctor_name_text") or doctor.get("full_name", "غير محدد")

        att_recs = _get_all_docs('attendance_records')
        subject_sessions = [s for s in _get_all_docs('sessions') if s.get('subject_name') == r.get('subject')]
        sub_session_ids = {s['_id'] for s in subject_sessions}
        attended = len(set(a.get('student_id') for a in att_recs if a.get('session_id') in sub_session_ids))
        rate = round(attended / (total_students or 1) * 100, 1)

        def fmt_time(t):
            if not t:
                return ""
            if isinstance(t, str):
                return t[:5]
            return str(t)

        result[day_name].append({
            "id": r.get("_id"),
            "subject": r.get("subject"),
            "group": r.get("group_name"),
            "doctor": doctor_name,
            "slot": r.get("slot_number", 1),
            "start": fmt_time(r.get("start_time")),
            "end": fmt_time(r.get("end_time")),
            "hall": r.get("hall", ""),
            "attendance_rate": rate
        })

    return jsonify(result)


# ==============================
# GET /dashboard/student/schedule
# ==============================
@dashboard_bp.route("/student/schedule", methods=["GET"])
@jwt_required()
def get_student_schedule():
    return get_schedule()


# ==============================
# GET /dashboard/student/attendance
# ==============================
@dashboard_bp.route("/student/attendance", methods=["GET"])
@jwt_required()
def get_student_attendance():
    student_id = get_jwt_identity()
    subject = request.args.get("subject")
    if not subject:
        return jsonify({"success": False, "message": "subject مطلوب"}), 400

    sessions = _get_all_docs('sessions', [('subject_name', '==', subject)])
    att_recs = _get_all_docs('attendance_records', [('student_id', '==', student_id)])
    att_map = {r.get('session_id'): r for r in att_recs}

    records = {}
    for s in sessions:
        w = s.get('week_number')
        if not w:
            continue
        if s.get('status') == 'cancelled':
            records[w] = {"status": "cancelled"}
        elif s['_id'] in att_map and att_map[s['_id']].get('status') == 'present':
            records[w] = {"status": "present"}
        else:
            records[w] = {"status": "absent"}

    return jsonify({"success": True, "records": records})


# ==============================
# GET /dashboard/reports
# ==============================
@dashboard_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports():
    date_from = request.args.get("from", "")
    date_to = request.args.get("to", "")
    subject = request.args.get("subject", "")
    current_user_id = get_jwt_identity()

    all_sessions = _get_all_docs('sessions')
    if date_from:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] >= date_from]
    if date_to:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] <= date_to]
    if subject:
        all_sessions = [s for s in all_sessions if s.get('subject_name') == subject]
    total_sessions = len(all_sessions)
    session_ids = {s['_id'] for s in all_sessions}

    all_students = _get_all_docs('students')
    total_students = len(all_students)

    all_att = _get_all_docs('attendance_records')
    filtered_att = [r for r in all_att if r.get('session_id') in session_ids]
    if date_from:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] >= date_from]
    if date_to:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] <= date_to]
    total_present = len(filtered_att)

    att_by_student = {}
    for r in filtered_att:
        sid = r.get('student_id')
        att_by_student[sid] = att_by_student.get(sid, 0) + 1

    students_result = []
    for st in all_students:
        attended = att_by_student.get(st['_id'], 0)
        students_result.append({
            "name": st.get('full_name', ''),
            "attended": attended,
            "total_sessions": total_sessions,
            "rate": round(attended / (total_sessions or 1) * 100, 1),
            "absent": max(0, total_sessions - attended)
        })
    students_result.sort(key=lambda x: x['attended'], reverse=True)

    subjects_list = list(set(
        s.get('subject_name') for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('subject_name')
    ))

    max_possible = total_sessions * total_students
    present_pct = round(total_present / (max_possible or 1) * 100, 1)
    absent_pct = round((max_possible - total_present) / (max_possible or 1) * 100, 1)

    return jsonify({
        "summary": {
            "total_sessions": total_sessions,
            "total_students": total_students,
            "present_pct": present_pct,
            "absent_pct": absent_pct
        },
        "students": students_result[:50],
        "subjects": subjects_list
    })


# ==============================
# GET /dashboard/current-session
# ==============================
@dashboard_bp.route("/current-session", methods=["GET"])
@jwt_required()
def get_current_session():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    sessions = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    today_sessions = [s for s in sessions if s.get('start_time', '')[:10] == today_str]

    if not today_sessions:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    active = None
    for s in sorted(today_sessions, key=lambda x: x.get('start_time', ''), reverse=True):
        start_str = s.get('start_time', '')
        try:
            start_dt = datetime.fromisoformat(start_str)
            if datetime.utcnow() - start_dt > timedelta(hours=8):
                db.collection('sessions').document(s['_id']).update({
                    'status': 'completed',
                    'end_time': datetime.utcnow().isoformat()
                })
                continue
        except Exception:
            pass
        active = s
        break

    if not active:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    return jsonify({
        "session_id": active['_id'],
        "subject": active.get('subject_name'),
        "started_at": active.get('start_time'),
        "week_number": active.get('week_number'),
        "doctor_id": active.get('doctor_id')
    })


# ==============================
# POST /dashboard/sessions/start
# ==============================
@dashboard_bp.route("/sessions/start", methods=["POST"])
@jwt_required()
def start_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json() or {}
    subject = data.get("subject", "").strip()

    if not subject:
        return jsonify({"success": False, "message": "يجب تحديد المادة"}), 400

    week_number = _get_current_academic_week()
    today_str = date.today().isoformat()

    existing = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    existing_today = [s for s in existing if s.get('start_time', '')[:10] == today_str]
    if existing_today:
        return jsonify({
            "success": True,
            "session_id": existing_today[0]['_id'],
            "message": "يوجد جلسة مفتوحة بالفعل"
        })

    new_doc = db.collection('sessions').add({
        "doctor_id": current_user_id,
        "subject_name": subject,
        "week_number": week_number,
        "status": "active",
        "start_time": datetime.utcnow().isoformat()
    })
    new_id = new_doc[1].id
    return jsonify({"success": True, "session_id": new_id, "message": "تم بدء الجلسة بنجاح"})


# ==============================
# POST /dashboard/sessions/end
# ==============================
@dashboard_bp.route("/sessions/end", methods=["POST"])
@jwt_required()
def end_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    active = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id), ('status', '==', 'active')])
        if s.get('start_time', '')[:10] == today_str
    ]
    if not active:
        return jsonify({"success": False, "message": "لا توجد جلسة مفتوحة لإنهائها"}), 404

    session = sorted(active, key=lambda x: x.get('start_time', ''), reverse=True)[0]
    db.collection('sessions').document(session['_id']).update({
        'status': 'completed',
        'end_time': datetime.utcnow().isoformat()
    })
    return jsonify({"success": True, "message": "تم إنهاء الجلسة", "subject": session.get('subject_name', ''), "warnings": []})


# ==============================
# Grade Components & Grades
# ==============================
@dashboard_bp.route("/grade-components", methods=["GET"])
@jwt_required()
def get_grade_components():
    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "").strip()
    filters = [('doctor_id', '==', current_user_id)]
    if subject:
        filters.append(('subject_name', '==', subject))
    components = _get_all_docs('grade_components', filters)
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))
    return jsonify({"success": True, "components": components})


@dashboard_bp.route("/grade-components", methods=["POST"])
@jwt_required()
def add_grade_component():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject = data.get("subject_name", "").strip()
    name = data.get("component_name", "").strip()
    max_score = data.get("max_score", 0)
    if not subject or not name or not max_score:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    new_doc = db.collection('grade_components').add({
        "subject_name": subject,
        "doctor_id": current_user_id,
        "component_name": name,
        "max_score": max_score
    })
    return jsonify({"success": True, "message": "تم إضافة المكون بنجاح", "id": new_doc[1].id})


@dashboard_bp.route("/grade-components/<comp_id>", methods=["DELETE"])
@jwt_required()
def delete_grade_component(comp_id):
    db.collection('grade_components').document(str(comp_id)).delete()
    return jsonify({"success": True})


@dashboard_bp.route("/grades", methods=["GET"])
@jwt_required()
def get_grades():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "current_subject": "", "components": []})

    target_subject = subject if subject and subject in doctor_subjects else doctor_subjects[0]

    components = _get_all_docs('grade_components', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))

    all_students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    grades_data = _get_all_docs('student_grades')

    student_map = {s['_id']: {**s, "name": s.get('full_name', ''), "id": s['_id'], "grades": {}, "total": 0} for s in all_students}
    comp_ids = {c['_id'] for c in components}

    for g in grades_data:
        if g.get('component_id') in comp_ids:
            sid = g.get('student_id')
            if sid in student_map:
                student_map[sid]['grades'][str(g['component_id'])] = float(g.get('score', 0))
                student_map[sid]['total'] += float(g.get('score', 0))

    return jsonify({
        "students": list(student_map.values()),
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "components": components
    })


@dashboard_bp.route("/grades", methods=["POST"])
@jwt_required()
def save_grades_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    grades_list = data.get("grades", [])
    if not grades_list:
        return jsonify({"success": False, "message": "لا يوجد بيانات للحفظ"}), 400

    valid_comp_ids = {c['_id'] for c in _get_all_docs('grade_components', [('doctor_id', '==', current_user_id)])}

    for g in grades_list:
        student_id = g.get("student_id")
        component_id = g.get("component_id")
        score = g.get("score")
        if not student_id or not component_id or score is None:
            continue
        if str(component_id) not in valid_comp_ids:
            continue
        existing = list(
            db.collection('student_grades')
            .where(filter=FieldFilter('student_id', '==', str(student_id)))
            .where(filter=FieldFilter('component_id', '==', str(component_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"score": float(score)})
        else:
            db.collection('student_grades').add({
                "student_id": str(student_id),
                "component_id": str(component_id),
                "score": float(score)
            })

    return jsonify({"success": True, "message": "تم حفظ الدرجات بنجاح"})


@dashboard_bp.route("/student/grades", methods=["GET"])
@jwt_required()
def get_student_grades():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الـ endpoint للطلاب فقط"}), 403

    grades_data = _get_all_docs('student_grades', [('student_id', '==', user_id)])
    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    comp_map = {c['_id']: c for c in _get_all_docs('grade_components')}

    subject_map = {}
    for g in grades_data:
        comp = comp_map.get(g.get('component_id'), {})
        subj = comp.get('subject_name', '')
        if not subj:
            continue
        doctor = doctors_map.get(comp.get('doctor_id', ''), {})
        if subj not in subject_map:
            subject_map[subj] = {
                "subject": subj,
                "doctor_name": doctor.get('full_name', ''),
                "components": [],
                "total": 0,
                "total_max": 0
            }
        score = float(g.get('score', 0))
        max_s = float(comp.get('max_score', 0))
        subject_map[subj]['components'].append({
            "name": comp.get('component_name', ''),
            "score": score,
            "max": max_s
        })
        subject_map[subj]['total'] += score
        subject_map[subj]['total_max'] += max_s

    return jsonify({"grades": list(subject_map.values())})


# ==============================
# Weekly Attendance
# ==============================
def check_consecutive_absence(student_id, subject_name, doctor_id):
    records = _get_all_docs('attendance', [
        ('student_id', '==', str(student_id)),
        ('subject_name', '==', subject_name),
        ('doctor_id', '==', str(doctor_id))
    ])
    status_map = {r['week_number']: r['status'] for r in records}
    max_streak = current_streak = 0
    for week in range(1, 15):
        status = status_map.get(week)
        if status == 'absent':
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        elif status == 'cancelled':
            continue
        else:
            current_streak = 0

    has_warning = max_streak >= 3
    return {
        "has_warning": has_warning,
        "max_streak": max_streak,
        "current_streak": current_streak,
        "details": f"غاب {max_streak} أسابيع متتالية في مادة «{subject_name}»" if has_warning else ""
    }


@dashboard_bp.route("/attendance", methods=["POST"])
@jwt_required()
def save_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    student_id = str(data.get("student_id", ""))
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    status = data.get("status", "absent").strip()
    note = data.get("note", "").strip() or None

    if not student_id or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400
    if status not in ("present", "absent", "cancelled"):
        return jsonify({"success": False, "message": "الحالة غير صالحة"}), 400

    existing = list(
        db.collection('attendance')
        .where(filter=FieldFilter('student_id', '==', student_id))
        .where(filter=FieldFilter('subject_name', '==', subject_name))
        .where(filter=FieldFilter('week_number', '==', week_number))
        .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
        .limit(1).stream()
    )
    if existing:
        existing[0].reference.update({"status": status, "note": note})
    else:
        db.collection('attendance').add({
            "student_id": student_id,
            "doctor_id": str(current_user_id),
            "subject_name": subject_name,
            "week_number": week_number,
            "status": status,
            "note": note
        })

    warning = check_consecutive_absence(student_id, subject_name, current_user_id)
    return jsonify({
        "success": True,
        "message": "تم حفظ الحضور بنجاح",
        "warning": warning if warning["has_warning"] else None
    })


@dashboard_bp.route("/attendance/batch", methods=["POST"])
@jwt_required()
def save_attendance_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    records = data.get("records", [])
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")

    if not records or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    saved = 0
    warnings = []
    for rec in records:
        student_id = str(rec.get("student_id", ""))
        status = rec.get("status", "absent").strip()
        note = rec.get("note", "").strip() or None
        if not student_id or status not in ("present", "absent", "cancelled"):
            continue

        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', student_id))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": status, "note": note})
        else:
            db.collection('attendance').add({
                "student_id": student_id,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": status,
                "note": note
            })
        saved += 1

        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        if warning["has_warning"]:
            s_doc = db.collection('students').document(student_id).get()
            student_name = s_doc.to_dict().get('full_name', f'#{student_id}') if s_doc.exists else f'#{student_id}'
            warnings.append({
                "student_id": student_id,
                "student_name": student_name,
                "max_streak": warning["max_streak"],
                "details": warning["details"]
            })

    return jsonify({
        "success": True,
        "message": f"تم حفظ حضور {saved} طالب",
        "saved_count": saved,
        "warnings": warnings
    })


@dashboard_bp.route("/attendance", methods=["GET"])
@jwt_required()
def get_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "records": {}})

    target_subject = subject_name if subject_name and subject_name in doctor_subjects else doctor_subjects[0]

    students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    raw_records = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])

    records = {}
    for r in raw_records:
        sid = r['student_id']
        if sid not in records:
            records[sid] = {}
        records[sid][r['week_number']] = {"status": r['status'], "note": r.get('note')}

    return jsonify({
        "students": [{"id": s['_id'], "name": s.get('full_name', '')} for s in students],
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "records": records
    })


@dashboard_bp.route("/attendance/cancel-week", methods=["POST"])
@jwt_required()
def cancel_week():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    note = data.get("note", "محاضرة ملغاة").strip()

    if not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    all_students = _get_all_docs('students')
    for student in all_students:
        sid = str(student['_id'])
        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', sid))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": "cancelled", "note": note})
        else:
            db.collection('attendance').add({
                "student_id": sid,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": "cancelled",
                "note": note
            })

    return jsonify({
        "success": True,
        "message": f"تم إلغاء محاضرة الأسبوع {week_number} — {len(all_students)} طالب",
        "cancelled_count": len(all_students)
    })


@dashboard_bp.route("/attendance/check-absence/<student_id>", methods=["GET"])
@jwt_required()
def check_absence_endpoint(student_id):
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    if not subject_name:
        subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
        results = [{"subject": subj, **check_consecutive_absence(student_id, subj, current_user_id)} for subj in subjects]
        return jsonify({
            "student_id": student_id,
            "has_warning": any(r["has_warning"] for r in results),
            "subjects": results
        })
    else:
        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        return jsonify({"student_id": student_id, "subject": subject_name, **warning})


@dashboard_bp.route("/student/weekly-stats", methods=["GET"])
@jwt_required()
def get_student_weekly_stats():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    weekly = {str(w): {"present": 0, "absent": 0, "cancelled": 0} for w in range(1, 15)}
    totals = {"present": 0, "absent": 0, "cancelled": 0}

    for row in rows:
        wk = str(row.get("week_number", ""))
        st = row.get("status", "")
        if wk in weekly and st in totals:
            weekly[wk][st] += 1
            totals[st] += 1

    return jsonify({"weekly": weekly, "totals": totals})


@dashboard_bp.route("/warnings", methods=["GET"])
@jwt_required()
def get_warnings():
    all_att = _get_all_docs('attendance')
    students_map = {s['_id']: s.get('full_name', '') for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_att:
        grouped[(r.get('student_id'), r.get('subject_name'))].append(r)

    warnings = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        consecutive = []
        current_streak = []
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                current_streak.append(rec['week_number'])
            else:
                if len(current_streak) >= 3:
                    consecutive = current_streak[:]
                current_streak = []
        if len(current_streak) >= 3:
            consecutive = current_streak[:]
        if len(consecutive) >= 3:
            warnings.append({
                "student_id": student_id,
                "student_name": students_map.get(str(student_id), ''),
                "subject": subject_name,
                "consecutive_absences": len(consecutive),
                "weeks": consecutive
            })

    return jsonify({"success": True, "warnings": warnings})


@dashboard_bp.route("/student/warnings", methods=["GET"])
@jwt_required()
def get_student_warnings():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    by_subject = defaultdict(list)
    for r in rows:
        by_subject[r.get('subject_name', '')].append(r)

    warnings = []
    for subject_name, records in by_subject.items():
        total = sum(1 for r in records if r.get('status') != 'cancelled')
        attended = sum(1 for r in records if r.get('status') in ('present', 'late'))
        absent = sum(1 for r in records if r.get('status') == 'absent')
        if total <= 0:
            continue
        pct = round(attended / total * 100, 1)
        if pct < 75:
            warnings.append({
                "subject": subject_name,
                "current_percentage": pct,
                "attendance_percentage": pct,
                "consecutive_absences": absent,
                "weeks": []
            })

    return jsonify({"success": True, "warnings": warnings})


# ==============================
# GET /dashboard/ai-insights
# ==============================
@dashboard_bp.route("/ai-insights", methods=["GET"])
@jwt_required()
def get_ai_insights():
    current_user_id = get_jwt_identity()
    all_students = _get_all_docs('students')
    all_sessions = _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
    total_sessions = len(all_sessions)

    students_stats = []
    for st in all_students:
        att = _get_all_docs('attendance_records', [('student_id', '==', st['_id'])])
        lates = sum(1 for r in att if r.get('status') == 'late')
        absences = max(0, total_sessions - len(att))
        students_stats.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "total_sessions": total_sessions,
            "lates": lates,
            "absences": absences
        })

    try:
        from models.ai_engine import generate_insights
        insights = generate_insights(students_stats)
    except Exception:
        insights = []

    return jsonify(insights)
```

## backend/models/db_utils.py
- **Description:** Source code and definitions for `backend/models/db_utils.py`.

```python
"""
==========================================
Mushref System -- Safe DB Utilities (Firebase)
==========================================
"""

import logging
from config import db

logger = logging.getLogger(__name__)


def safe_query(collection, filters=None, fetch_one=False):
    """
    Query a Firestore collection safely.

    Args:
        collection (str):   Collection name (e.g. 'students')
        filters (list):     List of tuples [(field, op, value), ...]
        fetch_one (bool):   If True, return first result only

    Returns:
        (result, None)    on success
        (None, error_msg) on failure
    """
    try:
        ref = db.collection(collection)
        if filters:
            for field, op, value in filters:
                ref = ref.where(field, op, value)
        docs = ref.stream()
        results = [doc.to_dict() | {"_id": doc.id} for doc in docs]
        if fetch_one:
            return (results[0] if results else None), None
        return results, None
    except Exception as e:
        logger.error(f"[SAFE_QUERY ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في قاعدة البيانات"


def safe_write(collection, doc_id, data, merge=False):
    """
    Write a document to Firestore safely.

    Args:
        collection (str):  Collection name
        doc_id (str):      Document ID
        data (dict):       Data to write
        merge (bool):      If True, merge with existing doc

    Returns:
        (True, None)      on success
        (None, error_msg) on failure
    """
    try:
        db.collection(collection).document(str(doc_id)).set(data, merge=merge)
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_WRITE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في حفظ البيانات"


def safe_update(collection, doc_id, data):
    """Update specific fields in a document."""
    try:
        db.collection(collection).document(str(doc_id)).update(data)
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_UPDATE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في تحديث البيانات"


def safe_delete(collection, doc_id):
    """Delete a document from Firestore."""
    try:
        db.collection(collection).document(str(doc_id)).delete()
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_DELETE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في حذف البيانات"


def get_doc(collection, doc_id):
    """Get a single document by ID."""
    try:
        doc = db.collection(collection).document(str(doc_id)).get()
        if doc.exists:
            return doc.to_dict() | {"_id": doc.id}, None
        return None, None
    except Exception as e:
        logger.error(f"[GET_DOC ERROR] Collection: {collection} | ID: {doc_id} | Error: {e}")
        return None, "حدث خطأ في قاعدة البيانات"


def paginate_params(request_args, default_limit=50, max_limit=500):
    """Extract safe pagination parameters from request.args."""
    try:
        page = max(1, int(request_args.get('page', 1)))
        limit = min(max_limit, max(1, int(request_args.get('limit', default_limit))))
    except (ValueError, TypeError):
        page = 1
        limit = default_limit
    offset = (page - 1) * limit
    return {"limit": limit, "offset": offset, "page": page}


def build_success_response(data=None, message=None, **kwargs):
    """Build a standardized success JSON response dict."""
    response = {"success": True}
    if data is not None:
        response["data"] = data
    if message:
        response["message"] = message
    response.update(kwargs)
    return response


def build_error_response(message, code=None):
    """Build a standardized error JSON response dict."""
    response = {"success": False, "message": message}
    if code:
        response["error_code"] = code
    return response
```

## backend/pyrightconfig.json
- **Description:** Source code and definitions for `backend/pyrightconfig.json`.

```json
{
    "venvPath": "..",
    "venv": ".venv",
    "pythonVersion": "3.12",
    "include": [
        "."
    ]
}
```

## backend/requirements.txt
- **Description:** Source code and definitions for `backend/requirements.txt`.

```text
# ==========================================
# Mushref System — Python Dependencies
# ==========================================
# Install: pip install -r requirements.txt
# ==========================================

# ==========================================
# Flask & Extensions
# ==========================================
Flask==3.0.0
Flask-CORS==4.0.0
Flask-JWT-Extended==4.5.3
Flask-Limiter==3.5.0

# ==========================================
# Firebase (بدل MySQL)
# ==========================================
firebase-admin==6.4.0

# ==========================================
# Export & Utilities
# ==========================================
openpyxl==3.1.2
python-docx==1.2.0
Werkzeug==3.0.1

# ==========================================
# Security & Utilities
# ==========================================
bcrypt==4.1.2
python-dotenv==1.0.0

# ==========================================
# SMS & WhatsApp (OTP)
# ==========================================
twilio==9.0.0

# ==========================================
# Production (اختياري)
# ==========================================
# gunicorn==21.2.0
```

## backend/reset_passwords.py
- **Description:** Source code and definitions for `backend/reset_passwords.py`.

```python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from werkzeug.security import generate_password_hash
from config import db  # Firebase

students = [
    ('ai.znu.edu.eg@29212024100622', '29212024100622'),
    ('ai.znu.edu.eg@29212024100606', '29212024100606'),
    ('ai.znu.edu.eg@29212024100621', '29212024100621'),
    ('ai.znu.edu.eg@29212024100617', '29212024100617'),
    ('ai.znu.edu.eg@29212024100639', '29212024100639'),
    ('ai.znu.edu.eg@29212024100628', '29212024100628'),
    ('ai.znu.edu.eg@29212024100732', '29212024100732'),
]

students_ref = db.collection('students')

for email, pw in students:
    h = generate_password_hash(pw)

    # ابحث عن الطالب بالإيميل
    results = students_ref.where('email', '==', email).get()

    if results:
        for doc in results:
            doc.reference.update({'password_hash': h})
            print(f'✅ Updated: {email}')
    else:
        print(f'❌ Not found: {email}')

print('Done!')
```

## backend/routes/MODULE_BOUNDARIES.py
- **Description:** Source code and definitions for `backend/routes/MODULE_BOUNDARIES.py`.

```python
"""
==========================================
Mushref System -- Module Boundary Contracts
==========================================
Phase 4 Modularization Preparation — Added 2026-04-28

PURPOSE:
  This file defines the INTENDED module boundaries and interface contracts
  for a future modularization of dashboard.py and app.js.

  This file is DOCUMENTATION ONLY. It does not execute any logic.
  It serves as the roadmap for future extraction of dashboard.py
  into smaller, focused modules.

CURRENT STATE:
  dashboard.py (2258 lines) handles ALL of the following domains.
  Each domain below is a candidate for extraction into its own module.

DO NOT:
  - Use this file as executable code
  - Move functions without updating ALL callers first
  - Change API URLs when moving functions between files

HOW TO USE:
  When a future developer wants to extract a module:
  1. Read the relevant section below
  2. Create the new file
  3. Move the functions (don't change their internals)
  4. Update the import in dashboard.py to re-export the function
     (keeps backward compatibility with any future direct imports)
  5. Verify all API endpoints still respond correctly
==========================================
"""

# ==========================================
# MODULE: routes/doctor_stats.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Doctor-facing statistics and analytics
#
# Functions to extract:
#   - get_me()                → GET /dashboard/me
#   - get_stats()             → GET /dashboard/stats
#   - get_doctor_stats()      → GET /dashboard/doctor/stats
#   - get_at_risk_list()      → GET /dashboard/doctor/at-risk-list
#   - get_weekly()            → GET /dashboard/weekly
#   - get_absent_today()      → GET /dashboard/absent-today
#   - get_live_attendance()   → GET /dashboard/live-attendance
#   - get_ai_insights()       → GET /dashboard/ai-insights
#   - get_reports()           → GET /dashboard/reports
#   - send_notifications()    → POST /dashboard/notifications/send
#
# Dependencies:
#   - get_db()
#   - generate_insights() from ai_engine
#   - Config.EMAIL_* (for send_notifications)
#
# DB tables accessed:
#   users, students, subjects, sessions, attendance_records, attendance


# ==========================================
# MODULE: routes/student_api.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Student self-service endpoints
#
# Functions to extract:
#   - get_my_data()           → GET /dashboard/student/me
#   - get_student_schedule()  → GET /dashboard/student/schedule
#   - get_student_attendance() → GET /dashboard/student/attendance
#   - get_student_grades()    → GET /dashboard/student/grades
#   - upload_student_photo()  → POST /dashboard/student/me/photo
#
# Dependencies:
#   - get_db()
#
# DB tables accessed:
#   students, sessions, attendance_records, grade_components,
#   student_grades, users


# ==========================================
# MODULE: routes/session_manager.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Session lifecycle management
#
# Functions to extract:
#   - get_current_session()   → GET /dashboard/current-session
#   - start_session()         → POST /dashboard/sessions/start
#   - end_session()           → POST /dashboard/sessions/end
#   - check_consecutive_absence() → Internal helper
#
# Dependencies:
#   - get_db()
#
# DB tables accessed:
#   sessions, attendance, students


# ==========================================
# MODULE: routes/grade_manager.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Grade component and score management
#
# Functions to extract:
#   - get_grade_components()   → GET /dashboard/grade-components
#   - add_grade_component()    → POST /dashboard/grade-components
#   - delete_grade_component() → DELETE /dashboard/grade-components/<id>
#   - get_grades()             → GET /dashboard/grades
#   - save_grades_batch()      → POST /dashboard/grades
#
# Dependencies:
#   - get_db()
#
# DB tables accessed:
#   grade_components, student_grades, students, subjects


# ==========================================
# MODULE: routes/attendance_manager.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Manual weekly attendance (14-week system)
#
# Functions to extract:
#   - get_attendance_week()    → GET /dashboard/attendance
#   - save_attendance()        → POST /dashboard/attendance
#   - cancel_week()            → POST /dashboard/attendance/cancel
#
# Dependencies:
#   - get_db()
#   - check_consecutive_absence() (must come along or be shared)
#
# DB tables accessed:
#   attendance, students


# ==========================================
# MODULE: routes/student_admin.py (FUTURE)
# ==========================================
# Current location: dashboard.py
# Responsible for: Admin CRUD operations on students
#
# Functions to extract:
#   - get_students()           → GET /dashboard/students
#   - get_students_summary()   → GET /dashboard/students/summary
#   - add_student()            → POST /dashboard/students
#   - edit_student()           → PUT /dashboard/students/<id>
#   - delete_student_api()     → DELETE /dashboard/students/<id>
#   - update_me()              → PUT /dashboard/me
#
# Dependencies:
#   - get_db()
#   - werkzeug.security.generate_password_hash (for add_student)
#
# DB tables accessed:
#   students, users, attendance_records


# ==========================================
# FRONTEND MODULE BOUNDARIES (FUTURE)
# ==========================================
# Current location: app.js (3408 lines)
# Target: ES Modules (requires adding type="module" to script tag)
#
# api.js
#   - apiFetch()
#   - API constant
#
# auth.js
#   - doLogin(), doLogout()
#   - showDashboard(), showDoctorDashboard(), showStudentDashboard()
#   - TOKEN, CURRENT_USER globals
#
# doctor_ui.js
#   - showPage(), loadDashboardOverview()
#   - loadAttendancePage(), loadGradesPage()
#   - loadReportsPage(), loadSchedule()
#   - renderWeeklyChart(), renderDonutChart()
#
# student_ui.js
#   - showStudentPage(), loadStudentData()
#   - loadAcademicDashboard(), loadStudentAttendance()
#
# nfc.js
#   - nfcBuffer, nfcTimer, nfcReadingEnabled
#   - keyboard event listener
#   - submitNfcScan()
#   - playSuccess(), playError(), playDuplicate()
#
# utils.js
#   - t(ar, en) translation helper
#   - showToast()
#   - formatDate(), formatTime()
#   - initTheme(), toggleTheme()
#   - getLang(), setLanguage()
#
# NOTE: Frontend modularization requires careful handling of
#       circular dependencies and shared globals.
#       DO NOT modularize without a clear dependency map first.
```

## backend/routes/__init__.py
- **Description:** Source code and definitions for `backend/routes/__init__.py`.

```python

```

## backend/routes/attendance.py
- **Description:** Source code and definitions for `backend/routes/attendance.py`.

```python
"""
==========================================
Mushref System -- Attendance Model (Firebase)
==========================================
"""

import logging
from datetime import datetime
from config import db
from google.cloud.firestore_v1 import FieldFilter

logger = logging.getLogger(__name__)


def record_attendance(nfc_uid, session_id):
    """
    Record student attendance via NFC card scan.
    """
    from config import Config
    _test_mode = getattr(Config, 'TEST_MODE', False)

    if _test_mode:
        logger.warning(f"[TEST_MODE] Duplicate checks DISABLED | NFC: {nfc_uid}")

    try:
        # Step 1: Find student by NFC — بندور بـ nfc_card_id و card_id الاتنين
        student_list = list(
            db.collection('students')
              .where(filter=FieldFilter('nfc_card_id', '==', nfc_uid))
              .limit(1).stream()
        )
        if not student_list:
            student_list = list(
                db.collection('students')
                  .where(filter=FieldFilter('card_id', '==', nfc_uid))
                  .limit(1).stream()
            )

        if not student_list:
            return {
                "success": False,
                "message": "البطاقة غير مسجلة في النظام",
                "student_name": None,
                "student_photo": None
            }

        student_doc = student_list[0]
        student = student_doc.to_dict()
        student_id = student_doc.id

        # Step 2: Gate Validation
        try:
            from utils.gate_helpers import check_gate_today
            if not check_gate_today(student_id):
                db.collection('gate_violations').add({
                    "student_id": student_id,
                    "student_name": student.get("full_name"),
                    "session_id": session_id,
                    "attempt_time": datetime.utcnow().isoformat()
                })
                return {
                    "success": False,
                    "error": "gate_not_passed",
                    "message": "لم تقم بالمرور على بوابة الجامعة اليوم",
                    "student_name": student.get("full_name"),
                    "student_photo": None,
                    "http_status": 403
                }
        except Exception as gate_err:
            logger.warning(f"[GATE CHECK SKIPPED] {gate_err}")

        # Step 3: Get session details
        try:
            session_doc = db.collection('sessions').document(str(session_id)).get()
        except Exception as e:
            logger.error(f"[SESSION FETCH ERROR] {e}")
            return {"success": False, "message": "خطأ في جلب بيانات الجلسة", "student_name": None, "student_photo": None}

        if not session_doc.exists:
            return {"success": False, "message": "الجلسة غير موجودة", "student_name": student.get("full_name"), "student_photo": None}

        session = session_doc.to_dict()

        # Step 4: Reject if session not active
        if session.get("status") != "active":
            return {"success": False, "message": "الجلسة منتهية — لا يمكن تسجيل الحضور", "student_name": student.get("full_name"), "student_photo": None}

        # Step 5: Check duplicate
        if not _test_mode:
            existing = list(
                db.collection('attendance_records')
                  .where(filter=FieldFilter('student_id', '==', student_id))
                  .where(filter=FieldFilter('session_id', '==', str(session_id)))
                  .limit(1).stream()
            )
            if existing:
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره مسبقاً في هذه الجلسة",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }
        else:
            for doc in db.collection('attendance_records')\
                         .where(filter=FieldFilter('student_id', '==', student_id))\
                         .where(filter=FieldFilter('session_id', '==', str(session_id))).stream():
                doc.reference.delete()

        # Step 6: Check same subject + same week
        if not _test_mode:
            week_existing = list(
                db.collection('attendance_records')
                  .where(filter=FieldFilter('student_id', '==', student_id))
                  .where(filter=FieldFilter('subject_name', '==', session.get('subject_name')))
                  .where(filter=FieldFilter('week_number', '==', session.get('week_number')))
                  .limit(1).stream()
            )
            if week_existing:
                return {
                    "success": False,
                    "message": f"{student['full_name']} مسجل حضوره في مادة «{session['subject_name']}» هذا الأسبوع",
                    "duplicate": True,
                    "student_name": student.get("full_name"),
                    "student_photo": None
                }

        # Step 7: Record attendance
        db.collection('attendance_records').add({
            "student_id": student_id,
            "session_id": str(session_id),
            "subject_name": session.get("subject_name"),
            "week_number": session.get("week_number"),
            "status": "present",
            "scanned_at": datetime.utcnow().isoformat()
        })

        logger.info(f"[ATTENDANCE] {student['full_name']} -> session {session_id}")
        return {
            "success": True,
            "message": f"تم تسجيل حضور {student['full_name']}",
            "student_name": student.get("full_name"),
            "student_photo": None
        }

    except Exception as e:
        logger.error(f"[ATTENDANCE ERROR] {e}")
        return {"success": False, "message": "حدث خطأ أثناء تسجيل الحضور", "student_name": None, "student_photo": None}
```

## backend/routes/auth.py
- **Description:** Source code and definitions for `backend/routes/auth.py`.

```python
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from config import db
import logging
import traceback

logger = logging.getLogger(__name__)
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        password = data.get("password", "").strip()
        selected_role = data.get("role")

        if not email or not password:
            return jsonify({"success": False, "message": "البيانات غير مكتملة"}), 400

        user = None
        account_type = None

        if selected_role in ('doctor', 'admin'):
            # ← دور في doctors
            docs = db.collection('doctors').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'doctor'

        elif selected_role == 'student':
            docs = db.collection('students').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'student'

        else:
            # جرّب doctors الأول
            docs = db.collection('doctors').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'doctor'
            else:
                # جرّب students
                docs = db.collection('students').where(
                    'email', '==', email).limit(1).stream()
                result = list(docs)
                if result:
                    user = result[0].to_dict() | {"_doc_id": result[0].id}
                    account_type = 'student'

        if not user:
            return jsonify({"success": False, 
                          "message": "بيانات الاعتماد غير صحيحة"}), 401

        stored_password = user.get("password_hash") or user.get("password") or ""
        password_ok = False

        if stored_password.startswith("pbkdf2:") or stored_password.startswith("scrypt:"):
            password_ok = check_password_hash(stored_password, password)
        else:
            password_ok = (stored_password == password)

        if not password_ok:
            return jsonify({"success": False, 
                          "message": "بيانات الاعتماد غير صحيحة"}), 401

        actual_role = user.get("role", "student")

        if selected_role and actual_role != selected_role:
            role_ar = {'doctor': 'دكتور', 'admin': 'مدير', 'student': 'طالب'}
            return jsonify({
                "success": False,
                "message": f"هذا الحساب {role_ar.get(actual_role, actual_role)}"
            }), 403

        display_name = user.get("full_name") or user.get("username") or "مستخدم"
        user_id = user.get("_doc_id") or user.get("id") or ""

        token = create_access_token(
            identity=str(user_id),
            additional_claims={
                "role": actual_role,
                "name": display_name,
                "account_type": account_type
            }
        )

        return jsonify({
            "success": True,
            "token": token,
            "role": actual_role,
            "name": display_name,
            "photo_url": None
        }), 200

    except Exception as e:
        logger.error(f"[LOGIN ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "حدث خطأ في الخادم"}), 500
```

## backend/routes/dashboard.py
- **Description:** Source code and definitions for `backend/routes/dashboard.py`.

```python
"""
==========================================
Mushref System — Dashboard Routes (Firebase)
==========================================
"""

from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from werkzeug.utils import secure_filename
from config import db
import time
import os
import logging
from datetime import date, datetime, timedelta
from collections import defaultdict
from google.cloud.firestore_v1 import FieldFilter

logger = logging.getLogger(__name__)
dashboard_bp = Blueprint("dashboard", __name__)


def _get_current_academic_week():
    try:
        from config import Config
        semester_start = getattr(Config, "SEMESTER_START_DATE", None)
        if semester_start:
            if isinstance(semester_start, str):
                semester_start = datetime.strptime(semester_start, "%Y-%m-%d").date()
            delta = (date.today() - semester_start).days
            return max(1, min(14, delta // 7 + 1))
    except Exception:
        pass
    iso_week = date.today().isocalendar()[1]
    return max(1, min(14, iso_week % 14 or 14))


def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]


def _get_user_doc(user_id, claims):
    """Get user document from correct collection based on role."""
    role = claims.get("role", "student")
    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
        if doc.exists:
            return doc
    else:
        doc = db.collection('students').document(str(user_id)).get()
        if doc.exists:
            return doc
    return None


# ==============================
# GET /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    role = claims.get("role", "student")

    if role in ("doctor", "admin"):
        doc = db.collection('doctors').document(str(user_id)).get()
    else:
        doc = db.collection('students').document(str(user_id)).get()

    if not doc or not doc.exists:
        return jsonify({"msg": "مش لاقيه"}), 404

    user = doc.to_dict()
    user["name"] = user.pop("full_name", "") or ""
    user["id"] = doc.id

    if role in ("doctor", "admin"):
        subs = _get_all_docs('subjects', [('doctor_id', '==', user_id)])
        user["subjects"] = [
            {"name": s["subject_name"],
             "display": f"{s['subject_name']} — {s.get('level','')}" if s.get("level") else s["subject_name"]}
            for s in subs
        ]
    else:
        user["subjects"] = []

    return jsonify(user)


# ==============================
# PUT /dashboard/me
# ==============================
@dashboard_bp.route("/me", methods=["PUT"])
@jwt_required()
def update_me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    role = claims.get("role", "student")
    col = 'doctors' if role in ("doctor", "admin") else 'students'
    db.collection(col).document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/stats
# ==============================
@dashboard_bp.route("/stats", methods=["GET"])
@jwt_required()
def get_stats():
    try:
        current_user_id = get_jwt_identity()
        today_str = date.today().isoformat()

        total_students = len(_get_all_docs('students'))

        today_sessions = _get_all_docs('sessions', [
            ('doctor_id', '==', current_user_id),
            ('status', '==', 'active')
        ])
        session_ids_today = [s['_id'] for s in today_sessions if s.get('start_time', '').startswith(today_str)]

        present_set = set()
        for sid in session_ids_today:
            recs = _get_all_docs('attendance_records', [('session_id', '==', sid)])
            for r in recs:
                present_set.add(r.get('student_id'))

        present = len(present_set)
        absent = max(0, total_students - present)
        sessions_today = len(session_ids_today)

        return jsonify({
            "total_students": total_students,
            "present_today": present,
            "absent_today": absent,
            "sessions_today": sessions_today
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ==============================
# GET /dashboard/doctor/stats
# ==============================
@dashboard_bp.route("/doctor/stats", methods=["GET"])
@jwt_required()
def get_doctor_stats():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_att = _get_all_docs('attendance', filters)

    student_records = defaultdict(list)
    for r in all_att:
        student_records[r['student_id']].append(r)

    student_rates = []
    at_risk_set = set()
    for student_id, records in student_records.items():
        effective = sum(1 for r in records if r.get('status') in ('present', 'absent'))
        present = sum(1 for r in records if r.get('status') == 'present')
        if effective > 0:
            student_rates.append((present / effective) * 100)
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                if streak >= 3:
                    at_risk_set.add(student_id)
                    break
            elif rec.get('status') != 'cancelled':
                streak = 0

    total_students = len(student_rates)
    at_risk_students = len(at_risk_set)

    enrolled_students = None
    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs:
            level = sub_docs[0].get('level')
            if level:
                enrolled_students = len(_get_all_docs('students', [('level', '==', level)]))

    # ✅ الإصلاح: استخدم الأسبوع الدراسي الحالي بدل ISO Mon-Fri
    current_week = _get_current_academic_week()
    all_sessions = _get_all_docs('sessions', [('doctor_id', '==', current_user_id)] + (
        [('subject_name', '==', subject_filter)] if subject_filter else []
    ))
    
    # جيب sessions الأسبوع الحالي فقط
    current_week_sessions = [s for s in all_sessions if s.get('week_number') == current_week]
    
    weekly_set = set()
    for s in current_week_sessions:
        recs = _get_all_docs('attendance_records', [('session_id', '==', s['_id'])])
        for r in recs:
            if r.get('status') in ('present', 'late'):
                weekly_set.add(r.get('student_id'))

    return jsonify({
        "total_students": total_students,
        "at_risk_students": at_risk_students,
        "enrolled_students": enrolled_students,
        "weekly_present": len(weekly_set),
        "current_week": current_week,
    })


# ==============================
# GET /dashboard/doctor/at-risk-list
# ==============================
@dashboard_bp.route("/doctor/at-risk-list", methods=["GET"])
@jwt_required()
def get_at_risk_list():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))
    all_records = _get_all_docs('attendance', filters)

    students_map = {s['_id']: s for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_records:
        if r.get('status') in ('present', 'absent'):
            grouped[(r['student_id'], r['subject_name'])].append(r)

    at_risk_list = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = max_streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        if max_streak >= 3:
            student = students_map.get(str(student_id), {})
            at_risk_list.append({
                "student_id": student_id,
                "name": student.get("full_name", ""),
                "level": student.get("level", ""),
                "streak": max_streak,
                "subject": subject_name
            })

    at_risk_list.sort(key=lambda x: x["streak"], reverse=True)
    return jsonify({"success": True, "data": at_risk_list})


# ==============================
# GET /dashboard/weekly
# ==============================
@dashboard_bp.route("/weekly", methods=["GET"])
@jwt_required()
def get_weekly():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    # ✅ جيب عدد الطلاب المسجلين
    enrolled_students = 0
    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs and sub_docs[0].get('level'):
            enrolled_students = len(_get_all_docs('students', [('level', '==', sub_docs[0]['level'])]))
    if not enrolled_students:
        enrolled_students = len(_get_all_docs('students'))

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))
    all_sessions = _get_all_docs('sessions', sessions_filters)

    week_map = {i: {"present": 0, "absent": 0, "admin": 0} for i in range(1, 15)}
    weeks_with_sessions = set()

    for session in all_sessions:
        week = session.get('week_number')
        if not week or not (1 <= week <= 14):
            continue
        weeks_with_sessions.add(week)

        recs = _get_all_docs('attendance_records', [('session_id', '==', session['_id'])])
        seen = set()
        for r in recs:
            sid = r.get('student_id')
            if sid in seen:
                continue
            seen.add(sid)
            status = r.get('status', '')
            if status in ('present', 'late'):
                week_map[week]['present'] += 1
            elif status == 'حضور_اداري':
                # ✅ الإصلاح 3: اعتبر الإداري غياب في الرسم البياني
                week_map[week]['absent'] += 1
            else:
                week_map[week]['absent'] += 1

        # ✅ الإصلاح 2: الطلاب اللي معندهمش record = غايبين
        recorded = week_map[week]['present'] + week_map[week]['absent']
        if enrolled_students > recorded:
            week_map[week]['absent'] += (enrolled_students - recorded)

    # ✅ الأسابيع اللي فاتت وما فيهاش session = كل الطلاب غايبين
    current_week = _get_current_academic_week()
    for w in range(1, current_week):
        if w not in weeks_with_sessions:
            week_map[w]['absent'] = enrolled_students

    labels, present_data, absent_data, admin_data = [], [], [], []
    for i in range(1, 15):
        labels.append(f"الأسبوع {i}")
        present_data.append(week_map[i]['present'])
        absent_data.append(week_map[i]['absent'])
        admin_data.append(week_map[i]['admin'])

    return jsonify({
        "labels": labels,
        "present": present_data,
        "absent": absent_data,
        "admin": admin_data
    })
# ==============================
# GET /dashboard/absent-today
# ==============================
@dashboard_bp.route("/absent-today", methods=["GET"])
@jwt_required()
def get_absent_today():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()
    subject_filter = request.args.get("subject", "").strip()

    session_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        session_filters.append(('subject_name', '==', subject_filter))

    today_sessions = [
        s for s in _get_all_docs('sessions', session_filters)
        if s.get('start_time', '')[:10] == today_str
    ]

    present_ids = set()
    for s in today_sessions:
        for r in _get_all_docs('attendance_records', [('session_id', '==', s['_id'])]):
            present_ids.add(r.get('student_id'))

    if subject_filter:
        sub_docs = _get_all_docs('subjects', [
            ('doctor_id', '==', current_user_id),
            ('subject_name', '==', subject_filter)
        ])
        if sub_docs and sub_docs[0].get('level'):
            all_students = _get_all_docs('students', [('level', '==', sub_docs[0]['level'])])
        else:
            all_students = _get_all_docs('students')
    else:
        all_students = _get_all_docs('students')

    absent_list = [
        {"id": s['_id'], "name": s.get('full_name', ''), "email": s.get('email', ''), "total_absences": 0}
        for s in all_students
        if s['_id'] not in present_ids
    ][:20]

    sessions_sorted = sorted(
        _get_all_docs('sessions', [('doctor_id', '==', current_user_id)]),
        key=lambda x: x.get('start_time', ''), reverse=True
    )
    recent_subject = sessions_sorted[0].get('subject_name', '') if sessions_sorted else ''
    subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]

    return jsonify({"students": absent_list, "recent_subject": recent_subject, "subjects": subjects})

# ==============================
# GET /dashboard/live-attendance
# ==============================
@dashboard_bp.route("/live-attendance", methods=["GET"])
@jwt_required()
def get_live_attendance():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    monday = date.today() - timedelta(days=date.today().weekday())
    friday = monday + timedelta(days=4)
    monday_str = monday.isoformat()
    friday_str = friday.isoformat()

    sessions_filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        sessions_filters.append(('subject_name', '==', subject_filter))

    sessions = [
        s for s in _get_all_docs('sessions', sessions_filters)
        if monday_str <= s.get('start_time', '')[:10] <= friday_str
    ]

    records = []
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    for session in sessions:
        att_recs = _get_all_docs('attendance_records', [('session_id', '==', session['_id'])])
        for r in att_recs:
            if r.get('status') in ('present', 'late'):
                student = students_map.get(str(r.get('student_id')), {})
                scanned = r.get('scanned_at', '')
                time_str = scanned[11:16] if len(scanned) >= 16 else ''
                records.append({
                    "student_name": student.get('full_name', ''),
                    "photo_url": None,
                    "subject": session.get('subject_name', ''),
                    "time": time_str,
                    "status": "present"
                })

    records.sort(key=lambda x: x['time'], reverse=True)
    return jsonify(records[:100])


# ==============================
# GET /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["GET"])
@jwt_required()
def get_students():
    current_user_id = get_jwt_identity()
    search = request.args.get("search", "").lower()

    all_students = _get_all_docs('students')
    if search:
        all_students = [s for s in all_students
                        if search in s.get('full_name', '').lower()
                        or search in s.get('email', '').lower()]

    total_sessions = len(_get_all_docs('sessions', [('doctor_id', '==', current_user_id)]))

    # Fix: Fetch all attendance records once and aggregate in memory to avoid N+1 queries
    all_attendance_records = _get_all_docs('attendance_records')
    student_attendance_counts = defaultdict(int)
    for rec in all_attendance_records:
        if rec.get('status') in ('present', 'late'):
            student_attendance_counts[rec.get('student_id')] += 1

    result = []
    for st in all_students:
        attended = student_attendance_counts.get(st['_id'], 0)
        absences = max(0, total_sessions - attended)
        pct = round(attended / total_sessions * 100, 1) if total_sessions > 0 else 0
        result.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "email": st.get('email', ''),
            "nfc_uid": st.get('student_uid') or st.get('card_id') or st.get('nfc_card_id'),
            "photo_url": None,
            "total_sessions": total_sessions,
            "attended_count": attended,
            "absences": absences,
            "attendance_pct": pct,
            "at_risk": pct < 75 if total_sessions > 0 else False
        })

    result.sort(key=lambda x: x['name'])
    return jsonify(result)


# ==============================
# GET /dashboard/students/summary
# ==============================
@dashboard_bp.route("/students/summary", methods=["GET"])
@jwt_required()
def get_students_summary():
    total = len(_get_all_docs('students'))
    total_sessions = len(_get_all_docs('sessions'))
    total_records = len(_get_all_docs('attendance_records'))

    cutoff = (datetime.utcnow() - timedelta(days=7)).isoformat()
    active_docs = db.collection('attendance_records')\
                    .where(filter=FieldFilter('scanned_at', '>=', cutoff))\
                    .stream()
    active_students = len(set(doc.to_dict().get('student_id') for doc in active_docs))

    max_possible = total_sessions * total if total_sessions > 0 and total > 0 else 1
    attendance_pct = round(total_records / max_possible * 100, 1)

    at_risk = 0
    if total_sessions > 0:
        all_att_records = _get_all_docs('attendance_records')
        att_by_student = {}
        for r in all_att_records:
            sid = r.get('student_id')
            att_by_student[sid] = att_by_student.get(sid, 0) + 1
        for st in _get_all_docs('students'):
            attended = att_by_student.get(st['_id'], 0)
            if attended < total_sessions * 0.75:
                at_risk += 1

    return jsonify({
        "total": total,
        "active": active_students,
        "attendance_pct": attendance_pct,
        "at_risk": at_risk
    })


# ==============================
# POST /dashboard/students
# ==============================
@dashboard_bp.route("/students", methods=["POST"])
@jwt_required()
def add_student():
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "123")
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    existing = list(db.collection('students').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if existing:
        return jsonify({"success": False, "message": "البريد مسجّل مسبقاً"}), 409

    from werkzeug.security import generate_password_hash
    new_doc = db.collection('students').add({
        "full_name": name,
        "email": email,
        "password_hash": generate_password_hash(password),
        "student_uid": nfc_uid,
        "card_id": nfc_uid,
        "nfc_card_id": nfc_uid
    })
    return jsonify({"success": True, "id": new_doc[1].id, "message": "تم إضافة الطالب بنجاح"})


# ==============================
# PUT /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["PUT"])
@jwt_required()
def edit_student(sid):
    data = request.get_json() if request.is_json else request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    nfc_uid = data.get("nfc_uid", "").strip() or None

    if not name or not email:
        return jsonify({"success": False, "message": "الاسم والبريد مطلوبان"}), 400

    try:
        db.collection('students').document(str(sid)).update({
            "full_name": name,
            "email": email,
            "student_uid": nfc_uid,
            "card_id": nfc_uid,
            "nfc_card_id": nfc_uid
        })
    except Exception as e:
        logger.error(f"[EDIT STUDENT ERROR] {e}")
        return jsonify({"success": False, "message": "حدث خطأ أثناء التحديث"}), 500
    return jsonify({"success": True, "message": "تم تحديث بيانات الطالب"})


# ==============================
# DELETE /dashboard/students/<id>
# ==============================
@dashboard_bp.route("/students/<sid>", methods=["DELETE"])
@jwt_required()
def delete_student_api(sid):
    recs = db.collection('attendance_records')\
             .where(filter=FieldFilter('student_id', '==', str(sid))).stream()
    for r in recs:
        r.reference.delete()

    doc_ref = db.collection('students').document(str(sid))
    if not doc_ref.get().exists:
        return jsonify({"success": False, "message": "الطالب غير موجود"}), 404

    doc_ref.delete()
    return jsonify({"success": True, "message": "تم حذف الطالب"})


# ==============================
# GET /dashboard/student/me
# ==============================
@dashboard_bp.route("/student/me", methods=["GET"])
@jwt_required()
def get_my_data():
    user_id = get_jwt_identity()
    claims = get_jwt()
    account_type = claims.get("account_type", "student")

    if account_type == "student":
        doc = db.collection('students').document(str(user_id)).get()
    else:
        doc = db.collection('doctors').document(str(user_id)).get()

    if not doc.exists:
        return jsonify({"success": False, "message": "مش لاقيه"}), 404

    user = doc.to_dict()
    user_data = {
        "id": doc.id,
        "name": user.get("full_name", ""),
        "email": user.get("email", ""),
        "nfc_uid": user.get("student_uid") or user.get("card_id") or user.get("nfc_card_id"),
        "photo_url": None
    }

    all_sessions = _get_all_docs('sessions')
    total = len(all_sessions)
    present_recs = _get_all_docs('attendance_records', [
        ('student_id', '==', user_id),
        ('status', 'in', ['present', 'late'])
    ])
    attended = len(present_recs)

    subjects_list = []
    subjects_docs = _get_all_docs('subjects')
    for sub in subjects_docs:
        sub_sessions = [s for s in all_sessions if s.get('subject_name') == sub['subject_name']]
        sub_total = len(sub_sessions)
        sub_ids = [s['_id'] for s in sub_sessions]
        sub_attended = sum(
            1 for r in _get_all_docs('attendance_records', [('student_id', '==', user_id)])
            if r.get('session_id') in sub_ids and r.get('status') in ('present', 'late')
        )
        subjects_list.append({
            "subject": sub['subject_name'],
            "total": sub_total,
            "attended": sub_attended
        })

    log_recs = sorted(
        _get_all_docs('attendance_records', [('student_id', '==', user_id)]),
        key=lambda r: r.get('scanned_at', ''), reverse=True
    )[:20]

    sessions_map = {s['_id']: s for s in all_sessions}
    log = []
    for r in log_recs:
        session = sessions_map.get(r.get('session_id'), {})
        log.append({
            "date": r.get('scanned_at', '')[:10],
            "subject": session.get('subject_name', ''),
            "status": r.get('status', '')
        })

    return jsonify({
        "user": user_data,
        "stats": {
            "total_sessions": total,
            "attended": attended,
            "attendance_rate": round(attended / total * 100, 1) if total > 0 else 0
        },
        "subjects": subjects_list,
        "log": log
    })


# ==============================
# POST /dashboard/student/me/photo
# ==============================
@dashboard_bp.route("/student/me/photo", methods=["POST"])
@jwt_required()
def upload_student_photo():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الإجراء مخصص للطلاب فقط"}), 403

    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify({"success": False, "message": "لم يتم تحديد صورة"}), 400

    filename = secure_filename(photo.filename)
    unique_name = f"student_{user_id}_{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    photo.save(os.path.join(upload_dir, unique_name))
    photo_url = f"/static/uploads/{unique_name}"

    db.collection('students').document(str(user_id)).update({"photo_url": photo_url})
    return jsonify({"success": True, "photo_url": photo_url, "message": "تم تحديث الصورة"})


# ==============================
# GET /dashboard/schedule
# ==============================
@dashboard_bp.route("/schedule", methods=["GET"])
@jwt_required()
def get_schedule():
    try:
        schedule_docs = _get_all_docs('schedule')
    except Exception:
        return jsonify({})

    if not schedule_docs:
        return jsonify({})

    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    total_students = len(_get_all_docs('students'))

    day_ar = {
        'saturday': 'السبت', 'sunday': 'الأحد', 'monday': 'الإثنين',
        'tuesday': 'الثلاثاء', 'wednesday': 'الأربعاء',
        'thursday': 'الخميس', 'friday': 'الجمعة'
    }
    day_order = ['saturday', 'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday']

    result = {}
    for r in sorted(schedule_docs, key=lambda x: (
        day_order.index(x.get('day_of_week', 'saturday')) if x.get('day_of_week') in day_order else 99,
        x.get('slot_number', 1)
    )):
        day_key = r.get("day_of_week", "")
        day_name = day_ar.get(day_key, day_key)
        if day_name not in result:
            result[day_name] = []

        doctor_id = r.get("doctor_id")
        doctor = doctors_map.get(str(doctor_id), {}) if doctor_id else {}
        doctor_name = r.get("doctor_name_text") or doctor.get("full_name", "غير محدد")

        att_recs = _get_all_docs('attendance_records')
        subject_sessions = [s for s in _get_all_docs('sessions') if s.get('subject_name') == r.get('subject')]
        sub_session_ids = {s['_id'] for s in subject_sessions}
        attended = len(set(a.get('student_id') for a in att_recs if a.get('session_id') in sub_session_ids))
        rate = round(attended / (total_students or 1) * 100, 1)

        def fmt_time(t):
            if not t:
                return ""
            if isinstance(t, str):
                return t[:5]
            return str(t)

        result[day_name].append({
            "id": r.get("_id"),
            "subject": r.get("subject"),
            "group": r.get("group_name"),
            "doctor": doctor_name,
            "slot": r.get("slot_number", 1),
            "start": fmt_time(r.get("start_time")),
            "end": fmt_time(r.get("end_time")),
            "hall": r.get("hall", ""),
            "attendance_rate": rate
        })

    return jsonify(result)


# ==============================
# GET /dashboard/student/schedule
# ==============================
@dashboard_bp.route("/student/schedule", methods=["GET"])
@jwt_required()
def get_student_schedule():
    return get_schedule()

@dashboard_bp.route("/student/attendance", methods=["GET"])
@jwt_required()
def get_student_attendance():
    student_id = get_jwt_identity()
    subject = request.args.get("subject")
    if not subject:
        return jsonify({"success": False, "message": "subject مطلوب"}), 400

    sessions = _get_all_docs('sessions', [('subject_name', '==', subject)])
    att_recs = _get_all_docs('attendance_records', [('student_id', '==', str(student_id))])
    att_map = {str(r.get('session_id')): r for r in att_recs}
    records = {}
    for s in sessions:
        w = s.get('week_number')
        if not w:
            continue
        sid = str(s['_id'])

        if records.get(w, {}).get('status') == 'present':
            continue

        if s.get('status') == 'cancelled':
            if w not in records:
                records[w] = {"status": "cancelled"}
        elif sid in att_map and att_map[sid].get('status') == 'present':
            records[w] = {"status": "present"}
        elif sid in att_map and att_map[sid].get('status') == 'حضور_اداري':
            if w not in records:
                records[w] = {"status": "حضور_اداري"}
        else:
            if w not in records:
                records[w] = {"status": "absent"}

    return jsonify({"success": True, "records": records})
# ==============================
# GET /dashboard/reports
# ==============================
@dashboard_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports():
    date_from = request.args.get("from", "")
    date_to = request.args.get("to", "")
    subject = request.args.get("subject", "")
    current_user_id = get_jwt_identity()

    all_sessions = _get_all_docs('sessions')
    if date_from:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] >= date_from]
    if date_to:
        all_sessions = [s for s in all_sessions if s.get('start_time', '')[:10] <= date_to]
    if subject:
        all_sessions = [s for s in all_sessions if s.get('subject_name') == subject]
    total_sessions = len(all_sessions)
    session_ids = {s['_id'] for s in all_sessions}

    all_students = _get_all_docs('students')
    total_students = len(all_students)

    all_att = _get_all_docs('attendance_records')
    filtered_att = [r for r in all_att if r.get('session_id') in session_ids]
    if date_from:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] >= date_from]
    if date_to:
        filtered_att = [r for r in filtered_att if r.get('scanned_at', '')[:10] <= date_to]
    total_present = len(filtered_att)

    att_by_student = {}
    for r in filtered_att:
        sid = r.get('student_id')
        att_by_student[sid] = att_by_student.get(sid, 0) + 1

    students_result = []
    for st in all_students:
        attended = att_by_student.get(st['_id'], 0)
        students_result.append({
            "name": st.get('full_name', ''),
            "attended": attended,
            "total_sessions": total_sessions,
            "rate": round(attended / (total_sessions or 1) * 100, 1),
            "absent": max(0, total_sessions - attended)
        })
    students_result.sort(key=lambda x: x['attended'], reverse=True)

    subjects_list = list(set(
        s.get('subject_name') for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('subject_name')
    ))

    max_possible = total_sessions * total_students
    present_pct = round(total_present / (max_possible or 1) * 100, 1)
    absent_pct = round((max_possible - total_present) / (max_possible or 1) * 100, 1)

    return jsonify({
        "summary": {
            "total_sessions": total_sessions,
            "total_students": total_students,
            "present_pct": present_pct,
            "absent_pct": absent_pct
        },
        "students": students_result[:50],
        "subjects": subjects_list
    })


# ==============================
# GET /dashboard/current-session
# ==============================
@dashboard_bp.route("/current-session", methods=["GET"])
@jwt_required()
def get_current_session():
    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    sessions = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    today_sessions = [s for s in sessions if s.get('start_time', '')[:10] == today_str]

    if not today_sessions:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    active = None
    for s in sorted(today_sessions, key=lambda x: x.get('start_time', ''), reverse=True):
        start_str = s.get('start_time', '')
        try:
            start_dt = datetime.fromisoformat(start_str)
            if datetime.utcnow() - start_dt > timedelta(hours=8):
                db.collection('sessions').document(s['_id']).update({
                    'status': 'completed',
                    'end_time': datetime.utcnow().isoformat()
                })
                continue
        except Exception:
            pass
        active = s
        break

    if not active:
        return jsonify({"session_id": None, "message": "لا توجد جلسة مفتوحة اليوم"})

    return jsonify({
        "session_id": active['_id'],
        "subject": active.get('subject_name'),
        "started_at": active.get('start_time'),
        "week_number": active.get('week_number'),
        "doctor_id": active.get('doctor_id')
    })


# ==============================
# POST /dashboard/sessions/start
# ==============================
@dashboard_bp.route("/sessions/start", methods=["POST"])
@jwt_required()
def start_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json() or {}
    subject = data.get("subject", "").strip()

    if not subject:
        return jsonify({"success": False, "message": "يجب تحديد المادة"}), 400

    week_number = max(1, min(14, int(data.get("week_number") or _get_current_academic_week())))
    today_str = date.today().isoformat()

    existing = _get_all_docs('sessions', [
        ('doctor_id', '==', current_user_id),
        ('status', '==', 'active')
    ])
    existing_today = [s for s in existing if s.get('start_time', '')[:10] == today_str]
    if existing_today:
        return jsonify({
            "success": True,
            "session_id": existing_today[0]['_id'],
            "message": "يوجد جلسة مفتوحة بالفعل"
        })

    new_doc = db.collection('sessions').add({
        "doctor_id": current_user_id,
        "subject_name": subject,
        "week_number": week_number,
        "status": "active",
        "start_time": datetime.utcnow().isoformat()
    })
    new_id = new_doc[1].id
    return jsonify({"success": True, "session_id": new_id, "message": "تم بدء الجلسة بنجاح"})


# ==============================
# POST /dashboard/sessions/admin-attendance
# ==============================
@dashboard_bp.route("/sessions/admin-attendance", methods=["POST"])
@jwt_required()
def admin_attendance():
    from firebase_admin import firestore
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "غير مصرح"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json() or {}
    session_id = data.get("session_id")
    reason = data.get("reason", "").strip()

    if not session_id:
        return jsonify({"success": False, "message": "معرف الجلسة مطلوب"}), 400
    if not reason:
        return jsonify({"success": False, "message": "السبب مطلوب"}), 400

    session_ref = db.collection('sessions').document(session_id)
    session_doc = session_ref.get()
    if not session_doc.exists:
        return jsonify({"success": False, "message": "الجلسة غير موجودة"}), 404
        
    session_data = session_doc.to_dict()
    if session_data.get('doctor_id') != current_user_id:
        return jsonify({"success": False, "message": "هذه الجلسة لا تخصك"}), 403

    subject_name = session_data.get('subject_name')
    week_number = session_data.get('week_number')

    existing_admin = _get_all_docs('attendance_records', [
        ('session_id', '==', session_id),
        ('status', '==', 'حضور_اداري')
    ])
    if len(existing_admin) > 0:
        return jsonify({"success": False, "message": "تم تسجيل حضور إداري لهذه الجلسة مسبقاً"}), 400

    existing_records = _get_all_docs('attendance_records', [('session_id', '==', session_id)])
    existing_student_ids = {r.get('student_id') for r in existing_records}

    sub_docs = _get_all_docs('subjects', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name)
    ])
    
    if sub_docs and sub_docs[0].get('level'):
        level = sub_docs[0].get('level')
        all_students = _get_all_docs('students', [('level', '==', level)])
    else:
        all_students = _get_all_docs('students')

    batch = db.batch()
    records_added = 0
    batch_count = 0
    now_str = datetime.utcnow().isoformat()

    for st in all_students:
        student_id = st['_id']
        if student_id not in existing_student_ids:
            new_ref = db.collection('attendance_records').document()
            batch.set(new_ref, {
                "student_id": student_id,
                "student_name": st.get('full_name', st.get('name', '')),
                "session_id": session_id,
                "subject_id": subject_name,
                "subject_name": subject_name,
                "week_number": week_number,
                "doctor_id": current_user_id,
                "status": "حضور_اداري",
                "excuse": True,
                "reason": reason,
                "marked_by": "admin",
                "timestamp": firestore.SERVER_TIMESTAMP,
                "date": now_str[:10],
                "time": now_str[11:16],
                "affects_absence": False
            })
            records_added += 1
            batch_count += 1
            
            # Commit batch every 450 documents to avoid Firestore's 500 limit
            if batch_count >= 450:
                batch.commit()
                batch = db.batch()
                batch_count = 0

    if batch_count > 0:
        batch.commit()

    return jsonify({
        "success": True, 
        "message": f"تم تسجيل الحضور الإداري لـ {records_added} طلاب بنجاح"
    })


# ==============================
# POST /dashboard/sessions/end
# ==============================
@dashboard_bp.route("/sessions/end", methods=["POST"])
@jwt_required()
def end_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    active = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id), ('status', '==', 'active')])
        if s.get('start_time', '')[:10] == today_str
    ]
    if not active:
        return jsonify({"success": False, "message": "لا توجد جلسة مفتوحة لإنهائها"}), 404

    session = sorted(active, key=lambda x: x.get('start_time', ''), reverse=True)[0]
    db.collection('sessions').document(session['_id']).update({
        'status': 'completed',
        'end_time': datetime.utcnow().isoformat()
    })
    return jsonify({"success": True, "message": "تم إنهاء الجلسة", "subject": session.get('subject_name', ''), "warnings": []})


# ==============================
# Grade Components & Grades
# ==============================
@dashboard_bp.route("/grade-components", methods=["GET"])
@jwt_required()
def get_grade_components():
    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "").strip()
    filters = [('doctor_id', '==', current_user_id)]
    if subject:
        filters.append(('subject_name', '==', subject))
    components = _get_all_docs('grade_components', filters)
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))
    return jsonify({"success": True, "components": components})


@dashboard_bp.route("/grade-components", methods=["POST"])
@jwt_required()
def add_grade_component():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject = data.get("subject_name", "").strip()
    name = data.get("component_name", "").strip()
    max_score = data.get("max_score", 0)
    if not subject or not name or not max_score:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    new_doc = db.collection('grade_components').add({
        "subject_name": subject,
        "doctor_id": current_user_id,
        "component_name": name,
        "max_score": max_score
    })
    return jsonify({"success": True, "message": "تم إضافة المكون بنجاح", "id": new_doc[1].id})


@dashboard_bp.route("/grade-components/<comp_id>", methods=["DELETE"])
@jwt_required()
def delete_grade_component(comp_id):
    db.collection('grade_components').document(str(comp_id)).delete()
    return jsonify({"success": True})


@dashboard_bp.route("/grades", methods=["GET"])
@jwt_required()
def get_grades():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "current_subject": "", "components": []})

    target_subject = subject if subject and subject in doctor_subjects else doctor_subjects[0]

    components = _get_all_docs('grade_components', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])
    for c in components:
        c['max_score'] = float(c.get('max_score', 0))

    all_students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    grades_data = _get_all_docs('student_grades')

    student_map = {s['_id']: {**s, "name": s.get('full_name', ''), "id": s['_id'], "grades": {}, "total": 0} for s in all_students}
    comp_ids = {c['_id'] for c in components}

    for g in grades_data:
        if g.get('component_id') in comp_ids:
            sid = g.get('student_id')
            if sid in student_map:
                student_map[sid]['grades'][str(g['component_id'])] = float(g.get('score', 0))
                student_map[sid]['total'] += float(g.get('score', 0))

    return jsonify({
        "students": list(student_map.values()),
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "components": components
    })


@dashboard_bp.route("/grades", methods=["POST"])
@jwt_required()
def save_grades_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    grades_list = data.get("grades", [])
    if not grades_list:
        return jsonify({"success": False, "message": "لا يوجد بيانات للحفظ"}), 400

    valid_comp_ids = {c['_id'] for c in _get_all_docs('grade_components', [('doctor_id', '==', current_user_id)])}

    for g in grades_list:
        student_id = g.get("student_id")
        component_id = g.get("component_id")
        score = g.get("score")
        if not student_id or not component_id or score is None:
            continue
        if str(component_id) not in valid_comp_ids:
            continue
        existing = list(
            db.collection('student_grades')
            .where(filter=FieldFilter('student_id', '==', str(student_id)))
            .where(filter=FieldFilter('component_id', '==', str(component_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"score": float(score)})
        else:
            db.collection('student_grades').add({
                "student_id": str(student_id),
                "component_id": str(component_id),
                "score": float(score)
            })

    return jsonify({"success": True, "message": "تم حفظ الدرجات بنجاح"})


@dashboard_bp.route("/student/grades", methods=["GET"])
@jwt_required()
def get_student_grades():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("account_type") != "student":
        return jsonify({"success": False, "message": "هذا الـ endpoint للطلاب فقط"}), 403

    grades_data = _get_all_docs('student_grades', [('student_id', '==', user_id)])
    doctors_map = {u['_id']: u for u in _get_all_docs('doctors')}
    comp_map = {c['_id']: c for c in _get_all_docs('grade_components')}

    subject_map = {}
    for g in grades_data:
        comp = comp_map.get(g.get('component_id'), {})
        subj = comp.get('subject_name', '')
        if not subj:
            continue
        doctor = doctors_map.get(comp.get('doctor_id', ''), {})
        if subj not in subject_map:
            subject_map[subj] = {
                "subject": subj,
                "doctor_name": doctor.get('full_name', ''),
                "components": [],
                "total": 0,
                "total_max": 0
            }
        score = float(g.get('score', 0))
        max_s = float(comp.get('max_score', 0))
        subject_map[subj]['components'].append({
            "name": comp.get('component_name', ''),
            "score": score,
            "max": max_s
        })
        subject_map[subj]['total'] += score
        subject_map[subj]['total_max'] += max_s

    return jsonify({"grades": list(subject_map.values())})


# ==============================
# Weekly Attendance
# ==============================
def check_consecutive_absence(student_id, subject_name, doctor_id):
    records = _get_all_docs('attendance', [
        ('student_id', '==', str(student_id)),
        ('subject_name', '==', subject_name),
        ('doctor_id', '==', str(doctor_id))
    ])
    status_map = {r['week_number']: r['status'] for r in records}
    max_streak = current_streak = 0
    for week in range(1, 15):
        status = status_map.get(week)
        if status == 'absent':
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        elif status == 'cancelled':
            continue
        else:
            current_streak = 0

    has_warning = max_streak >= 3
    return {
        "has_warning": has_warning,
        "max_streak": max_streak,
        "current_streak": current_streak,
        "details": f"غاب {max_streak} أسابيع متتالية في مادة «{subject_name}»" if has_warning else ""
    }


@dashboard_bp.route("/attendance", methods=["POST"])
@jwt_required()
def save_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    student_id = str(data.get("student_id", ""))
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    status = data.get("status", "absent").strip()
    note = data.get("note", "").strip() or None

    if not student_id or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400
    if status not in ("present", "absent", "cancelled"):
        return jsonify({"success": False, "message": "الحالة غير صالحة"}), 400

    existing = list(
        db.collection('attendance')
        .where(filter=FieldFilter('student_id', '==', student_id))
        .where(filter=FieldFilter('subject_name', '==', subject_name))
        .where(filter=FieldFilter('week_number', '==', week_number))
        .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
        .limit(1).stream()
    )
    if existing:
        existing[0].reference.update({"status": status, "note": note})
    else:
        db.collection('attendance').add({
            "student_id": student_id,
            "doctor_id": str(current_user_id),
            "subject_name": subject_name,
            "week_number": week_number,
            "status": status,
            "note": note
        })

    warning = check_consecutive_absence(student_id, subject_name, current_user_id)
    return jsonify({
        "success": True,
        "message": "تم حفظ الحضور بنجاح",
        "warning": warning if warning["has_warning"] else None
    })


@dashboard_bp.route("/attendance/batch", methods=["POST"])
@jwt_required()
def save_attendance_batch():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    records = data.get("records", [])
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")

    if not records or not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    saved = 0
    warnings = []
    for rec in records:
        student_id = str(rec.get("student_id", ""))
        status = rec.get("status", "absent").strip()
        note = rec.get("note", "").strip() or None
        if not student_id or status not in ("present", "absent", "cancelled"):
            continue

        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', student_id))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": status, "note": note})
        else:
            db.collection('attendance').add({
                "student_id": student_id,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": status,
                "note": note
            })
        saved += 1

        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        if warning["has_warning"]:
            s_doc = db.collection('students').document(student_id).get()
            student_name = s_doc.to_dict().get('full_name', f'#{student_id}') if s_doc.exists else f'#{student_id}'
            warnings.append({
                "student_id": student_id,
                "student_name": student_name,
                "max_streak": warning["max_streak"],
                "details": warning["details"]
            })

    return jsonify({
        "success": True,
        "message": f"تم حفظ حضور {saved} طالب",
        "saved_count": saved,
        "warnings": warnings
    })


@dashboard_bp.route("/attendance", methods=["GET"])
@jwt_required()
def get_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    doctor_subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
    if not doctor_subjects:
        return jsonify({"students": [], "subjects": [], "records": {}})

    target_subject = subject_name if subject_name and subject_name in doctor_subjects else doctor_subjects[0]

    students = sorted(_get_all_docs('students'), key=lambda x: x.get('full_name', ''))
    raw_records = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', target_subject)
    ])

    records = {}
    for r in raw_records:
        sid = r['student_id']
        if sid not in records:
            records[sid] = {}
        records[sid][r['week_number']] = {"status": r['status'], "note": r.get('note')}

    return jsonify({
        "students": [{"id": s['_id'], "name": s.get('full_name', '')} for s in students],
        "subjects": doctor_subjects,
        "current_subject": target_subject,
        "records": records
    })


@dashboard_bp.route("/attendance/cancel-week", methods=["POST"])
@jwt_required()
def cancel_week():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    data = request.get_json()
    subject_name = data.get("subject_name", "").strip()
    week_number = data.get("week_number")
    note = data.get("note", "محاضرة ملغاة").strip()

    if not subject_name or not week_number:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    all_students = _get_all_docs('students')
    for student in all_students:
        sid = str(student['_id'])
        existing = list(
            db.collection('attendance')
            .where(filter=FieldFilter('student_id', '==', sid))
            .where(filter=FieldFilter('subject_name', '==', subject_name))
            .where(filter=FieldFilter('week_number', '==', week_number))
            .where(filter=FieldFilter('doctor_id', '==', str(current_user_id)))
            .limit(1).stream()
        )
        if existing:
            existing[0].reference.update({"status": "cancelled", "note": note})
        else:
            db.collection('attendance').add({
                "student_id": sid,
                "doctor_id": str(current_user_id),
                "subject_name": subject_name,
                "week_number": week_number,
                "status": "cancelled",
                "note": note
            })

    return jsonify({
        "success": True,
        "message": f"تم إلغاء محاضرة الأسبوع {week_number} — {len(all_students)} طالب",
        "cancelled_count": len(all_students)
    })


@dashboard_bp.route("/attendance/check-absence/<student_id>", methods=["GET"])
@jwt_required()
def check_absence_endpoint(student_id):
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "")

    if not subject_name:
        subjects = [s['subject_name'] for s in _get_all_docs('subjects', [('doctor_id', '==', current_user_id)])]
        results = [{"subject": subj, **check_consecutive_absence(student_id, subj, current_user_id)} for subj in subjects]
        return jsonify({
            "student_id": student_id,
            "has_warning": any(r["has_warning"] for r in results),
            "subjects": results
        })
    else:
        warning = check_consecutive_absence(student_id, subject_name, current_user_id)
        return jsonify({"student_id": student_id, "subject": subject_name, **warning})


@dashboard_bp.route("/student/weekly-stats", methods=["GET"])
@jwt_required()
def get_student_weekly_stats():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    weekly = {str(w): {"present": 0, "absent": 0, "cancelled": 0} for w in range(1, 15)}
    totals = {"present": 0, "absent": 0, "cancelled": 0}

    for row in rows:
        wk = str(row.get("week_number", ""))
        st = row.get("status", "")
        if wk in weekly and st in totals:
            weekly[wk][st] += 1
            totals[st] += 1

    return jsonify({"weekly": weekly, "totals": totals})


@dashboard_bp.route("/warnings", methods=["GET"])
@jwt_required()
def get_warnings():
    all_att = _get_all_docs('attendance')
    students_map = {s['_id']: s.get('full_name', '') for s in _get_all_docs('students')}

    grouped = defaultdict(list)
    for r in all_att:
        grouped[(r.get('student_id'), r.get('subject_name'))].append(r)

    warnings = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        consecutive = []
        current_streak = []
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                current_streak.append(rec['week_number'])
            else:
                if len(current_streak) >= 3:
                    consecutive = current_streak[:]
                current_streak = []
        if len(current_streak) >= 3:
            consecutive = current_streak[:]
        if len(consecutive) >= 3:
            warnings.append({
                "student_id": student_id,
                "student_name": students_map.get(str(student_id), ''),
                "subject": subject_name,
                "consecutive_absences": len(consecutive),
                "weeks": consecutive
            })

    return jsonify({"success": True, "warnings": warnings})


@dashboard_bp.route("/student/warnings", methods=["GET"])
@jwt_required()
def get_student_warnings():
    student_id = get_jwt_identity()
    rows = _get_all_docs('attendance', [('student_id', '==', str(student_id))])

    by_subject = defaultdict(list)
    for r in rows:
        by_subject[r.get('subject_name', '')].append(r)

    warnings = []
    for subject_name, records in by_subject.items():
        total = sum(1 for r in records if r.get('status') != 'cancelled')
        attended = sum(1 for r in records if r.get('status') in ('present', 'late'))
        absent = sum(1 for r in records if r.get('status') == 'absent')
        if total <= 0:
            continue
        pct = round(attended / total * 100, 1)
        if pct < 75:
            warnings.append({
                "subject": subject_name,
                "current_percentage": pct,
                "attendance_percentage": pct,
                "consecutive_absences": absent,
                "weeks": []
            })

    return jsonify({"success": True, "warnings": warnings})


# ==============================
# GET /dashboard/ai-insights
# ==============================
@dashboard_bp.route("/ai-insights", methods=["GET"])
@jwt_required()
def get_ai_insights():
    current_user_id = get_jwt_identity()
    all_students = _get_all_docs('students')
    all_sessions = _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
    total_sessions = len(all_sessions)

    # Sort all sessions by week number to track consecutive absences
    occurred_weeks = sorted(list(set([s.get('week_number', 0) for s in all_sessions if s.get('week_number')])))
    
    # For recent_absences, consider the last 3 weeks
    recent_weeks_threshold = occurred_weeks[-3:] if len(occurred_weeks) >= 3 else occurred_weeks

    students_stats = []
    for st in all_students:
        att = _get_all_docs('attendance_records', [('student_id', '==', st['_id'])])
        lates = sum(1 for r in att if r.get('status') == 'late')
        absences = max(0, total_sessions - len(att))
        
        # Determine which weeks the student attended
        attended_weeks = set([r.get('week_number', 0) for r in att if r.get('week_number')])
        
        # Calculate streaks
        current_streak = 0
        max_streak = 0
        recent_absences = 0
        
        for w in occurred_weeks:
            if w not in attended_weeks:
                current_streak += 1
                max_streak = max(max_streak, current_streak)
                if w in recent_weeks_threshold:
                    recent_absences += 1
            else:
                current_streak = 0
                
        students_stats.append({
            "id": st['_id'],
            "name": st.get('full_name', ''),
            "total_sessions": total_sessions,
            "lates": lates,
            "absences": absences,
            "max_streak": max_streak,
            "recent_absences": recent_absences
        })

    try:
        from models.ai_engine import generate_insights
        insights = generate_insights(students_stats)
    except Exception:
        insights = []

    return jsonify(insights)
```

## backend/routes/drive.py
- **Description:** Source code and definitions for `backend/routes/drive.py`.

```python
"""
==========================================
Mushref System — Academic Drive Routes
==========================================
"""

from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from werkzeug.utils import secure_filename
from google.cloud.firestore_v1 import SERVER_TIMESTAMP, FieldFilter
from google.cloud import firestore
from config import db
import time
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)
drive_bp = Blueprint("drive", __name__)

def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]

def _create_notification(category, title, message, subject, doctor_id):
    db.collection('notifications').add({
        "type": "academic_drive",
        "category": category,
        "title": title,
        "message": message,
        "subject": subject,
        "doctor_id": doctor_id,
        "created_at": SERVER_TIMESTAMP,
        "read_by": []
    })

# ==========================================
# POST /dashboard/drive/upload (Materials)
# ==========================================
@drive_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_file():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    description = request.form.get("description", "")
    category = request.form.get("category", "material")
    
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"success": False, "message": "No file provided"}), 400

    filename = secure_filename(file.filename)
    unique_name = f"drive_{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, unique_name)
    file.save(file_path)
    file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
    file_size_str = f"{file_size_mb:.1f} MB"
    
    storage_url = f"/static/uploads/{unique_name}"
    file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'other'

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_files').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "description": description,
        "file_type": file_type,
        "storage_url": storage_url,
        "file_size": file_size_str,
        "category": category,
        "upload_date": SERVER_TIMESTAMP,
        "uploaded_by_name": doctor_name
    })

    _create_notification(
        "file",
        "تم رفع ملف جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "File uploaded successfully"})

# ==========================================
# POST /dashboard/drive/video
# ==========================================
@drive_bp.route("/video", methods=["POST"])
@jwt_required()
def upload_video():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    video_type = request.form.get("video_type", "youtube") # 'upload' | 'youtube'
    
    url = ""
    if video_type == "upload":
        file = request.files.get("file")
        if not file or not file.filename:
            return jsonify({"success": False, "message": "No video file provided"}), 400
        filename = secure_filename(file.filename)
        unique_name = f"video_{int(time.time())}_{filename}"
        upload_dir = current_app.config['UPLOAD_FOLDER']
        file.save(os.path.join(upload_dir, unique_name))
        url = f"/static/uploads/{unique_name}"
    else:
        url = request.form.get("url", "")

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_videos').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "video_type": video_type,
        "url": url,
        "thumbnail": "",
        "upload_date": SERVER_TIMESTAMP
    })

    _create_notification(
        "video",
        "تم رفع فيديو جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Video added successfully"})

# ==========================================
# POST /dashboard/drive/exam
# ==========================================
@drive_bp.route("/exam", methods=["POST"])
@jwt_required()
def add_exam():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    category = request.form.get("category", "exam") # امتحان / مراجعة / شيت / واجب
    due_date = request.form.get("due_date", "")

    file = request.files.get("file")
    storage_url = ""
    file_type = "other"
    file_size_str = "0 MB"
    if file and file.filename:
        filename = secure_filename(file.filename)
        unique_name = f"exam_{int(time.time())}_{filename}"
        upload_dir = current_app.config['UPLOAD_FOLDER']
        file_path = os.path.join(upload_dir, unique_name)
        file.save(file_path)
        storage_url = f"/static/uploads/{unique_name}"
        file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'other'
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        file_size_str = f"{file_size_mb:.1f} MB"

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_files').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "description": f"Due Date: {due_date}",
        "file_type": file_type,
        "storage_url": storage_url,
        "file_size": file_size_str,
        "category": category,
        "upload_date": SERVER_TIMESTAMP,
        "uploaded_by_name": doctor_name
    })

    _create_notification(
        "exam",
        "تم رفع امتحان/واجب جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Exam added successfully"})

# ==========================================
# POST /dashboard/drive/announcement
# ==========================================
@drive_bp.route("/announcement", methods=["POST"])
@jwt_required()
def add_announcement():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    data = request.get_json() if request.is_json else request.form
    subject_name = data.get("subject_name", "")
    title = data.get("title", "")
    body = data.get("body", "")
    priority = data.get("priority", "normal") # normal|important|urgent

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_announcements').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "body": body,
        "priority": priority,
        "created_at": SERVER_TIMESTAMP,
        "doctor_name": doctor_name
    })

    _create_notification(
        "announcement",
        "إعلان جديد",
        f"الدكتور {doctor_name} أضاف إعلان جديد في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Announcement added successfully"})

# ==========================================
# DELETE /dashboard/drive/<item_id>
# ==========================================
@drive_bp.route("/<item_id>", methods=["DELETE"])
@jwt_required()
def delete_item(item_id):
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403
    
    deleted = False
    for coll in ['drive_files', 'drive_videos', 'drive_announcements']:
        doc_ref = db.collection(coll).document(item_id)
        if doc_ref.get().exists:
            doc_ref.delete()
            deleted = True
            break
            
    if deleted:
        return jsonify({"success": True, "message": "Item deleted successfully"})
    else:
        return jsonify({"success": False, "message": "Item not found"}), 404

# ==========================================
# GET Endpoints for Students/Doctors
# ==========================================
@drive_bp.route("/files", methods=["GET"])
@jwt_required()
def get_files():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    files = _get_all_docs('drive_files', filters)
    materials = [f for f in files if f.get('category') in ('material', 'pdf', 'ppt')]
    return jsonify({"success": True, "data": materials})

@drive_bp.route("/videos", methods=["GET"])
@jwt_required()
def get_videos():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    videos = _get_all_docs('drive_videos', filters)
    return jsonify({"success": True, "data": videos})

@drive_bp.route("/exams", methods=["GET"])
@jwt_required()
def get_exams():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    files = _get_all_docs('drive_files', filters)
    exams = [f for f in files if f.get('category') in ('exam', 'review', 'sheet', 'homework')]
    return jsonify({"success": True, "data": exams})

@drive_bp.route("/announcements", methods=["GET"])
@jwt_required()
def get_announcements():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    announcements = _get_all_docs('drive_announcements', filters)
    return jsonify({"success": True, "data": announcements})

@drive_bp.route("/notifications/unread", methods=["GET"])
@jwt_required()
def get_unread_notifications():
    user_id = get_jwt_identity()
    notifications = _get_all_docs('notifications', [("type", "==", "academic_drive")])
    unread = [n for n in notifications if str(user_id) not in n.get("read_by", [])]
    return jsonify({"success": True, "count": len(unread), "data": unread})

@drive_bp.route("/notifications/mark-read", methods=["POST"])
@jwt_required()
def mark_read():
    user_id = get_jwt_identity()
    notifications = _get_all_docs('notifications', [("type", "==", "academic_drive")])
    for n in notifications:
        if str(user_id) not in n.get("read_by", []):
            db.collection('notifications').document(n['_id']).update({
                "read_by": firestore.ArrayUnion([str(user_id)])
            })
    return jsonify({"success": True})
```

## backend/routes/export.py
- **Description:** Source code and definitions for `backend/routes/export.py`.

```python
from flask import Blueprint, jsonify, request, send_file
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from config import db
from google.cloud.firestore_v1 import FieldFilter
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from docx import Document
from datetime import date
import io

export_bp = Blueprint("export", __name__)

# ── Shared Styles ──────────────────────────────────────────────────
_header_font = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
_header_fill = PatternFill(start_color='0099CC', end_color='0099CC', fill_type='solid')
_header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
_cell_font = Font(name='Cairo', size=11)
_cell_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
_thin_border = Border(
    left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
    top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
)
_present_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
_absent_fill  = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
_cancelled_fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
_title_font = Font(name='Cairo', bold=True, size=14, color='1A3C5E')
_subtitle_font = Font(name='Cairo', bold=True, size=11, color='555555')
_status_display = {'present': 'Present', 'absent': 'Absent', 'cancelled': 'Cancelled'}


def _apply_cell_style(cell, font=None, align=None, fill=None, border=None):
    if font:   cell.font = font
    if align:  cell.alignment = align
    if fill:   cell.fill = fill
    if border: cell.border = border


def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]


# ==============================
# GET /export/attendance/<session_id>
# ==============================
@export_bp.route("/attendance/<session_id>", methods=["GET"])
@jwt_required()
def export_attendance(session_id):
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    # Get session info
    session_doc = db.collection('sessions').document(str(session_id)).get()
    session_info = session_doc.to_dict() if session_doc.exists else {}

    # Get attendance records with student info
    att_recs = _get_all_docs('attendance_records', [('session_id', '==', str(session_id))])
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    records = []
    for r in sorted(att_recs, key=lambda x: x.get('scanned_at', '')):
        student = students_map.get(str(r.get('student_id')), {})
        records.append({
            "name": student.get('full_name', ''),
            "student_level": student.get('level', ''),
            "subject": session_info.get('subject_name', ''),
            "week_number": session_info.get('week_number', 1),
            "scanned_at": r.get('scanned_at', ''),
            "status": r.get('status', 'present')
        })

    # Build Excel
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "حضور"
    ws.sheet_view.rightToLeft = True

    header_font = Font(name='Cairo', bold=True, size=13, color='FFFFFF')
    header_fill = PatternFill(start_color='1A1A2E', end_color='1A1A2E', fill_type='solid')
    header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    thin_border = Border(
        left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
    )
    normal_font = Font(name='Cairo', size=12)
    normal_align = Alignment(horizontal='center', vertical='center')
    name_font = Font(name='Cairo', bold=True, size=14, color='006100')
    name_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    week_font = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
    week_fill = PatternFill(start_color='0070C0', end_color='0070C0', fill_type='solid')
    present_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    present_font = Font(name='Cairo', bold=True, size=12, color='006100')
    absent_fill  = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    absent_font  = Font(name='Cairo', bold=True, size=12, color='9C0006')
    cancelled_fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
    cancelled_font = Font(name='Cairo', bold=True, size=12, color='595959')

    headers = ["رقم", "اسم الطالب", "الفرقة/السنة", "رقم الأسبوع", "اسم المادة", "الحالة", "التاريخ والوقت"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font; cell.fill = header_fill
        cell.alignment = header_align; cell.border = thin_border

    status_display = {'present': 'حاضر', 'late': 'حاضر (متأخر)', 'absent': 'غائب', 'cancelled': 'ملغاة'}

    for i, r in enumerate(records, 2):
        row_num = i - 1
        ws.cell(row=i, column=1, value=row_num).font = normal_font
        ws.cell(row=i, column=1).alignment = normal_align
        ws.cell(row=i, column=1).border = thin_border

        c = ws.cell(row=i, column=2, value=r["name"])
        c.font = name_font; c.fill = name_fill
        c.alignment = Alignment(horizontal='right', vertical='center'); c.border = thin_border

        c = ws.cell(row=i, column=3, value=r.get("student_level") or "—")
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

        c = ws.cell(row=i, column=4, value=r.get("week_number") or 1)
        c.font = week_font; c.fill = week_fill; c.alignment = normal_align; c.border = thin_border

        c = ws.cell(row=i, column=5, value=r.get("subject") or "—")
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

        status = r.get("status") or "present"
        c = ws.cell(row=i, column=6, value=status_display.get(status, status))
        c.alignment = normal_align; c.border = thin_border
        if status in ('present', 'late'):
            c.font = present_font; c.fill = present_fill
        elif status == 'absent':
            c.font = absent_font; c.fill = absent_fill
        elif status == 'cancelled':
            c.font = cancelled_font; c.fill = cancelled_fill
        else:
            c.font = normal_font

        scanned = r.get("scanned_at", "")
        time_str = scanned[:16].replace("T", " ") if scanned else "—"
        c = ws.cell(row=i, column=7, value=time_str)
        c.font = normal_font; c.alignment = normal_align; c.border = thin_border

    ws.column_dimensions['A'].width = 8;  ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 18; ws.column_dimensions['D'].width = 14
    ws.column_dimensions['E'].width = 25; ws.column_dimensions['F'].width = 18
    ws.column_dimensions['G'].width = 22

    output = io.BytesIO()
    wb.save(output); output.seek(0)

    subject_name = session_info.get("subject_name", "Attendance")
    safe_subject = "".join(ch if ch.isalnum() or ch in (" ", "_", "-") else "_" for ch in str(subject_name)).strip().replace(" ", "_") or "Attendance"
    filename = f"{safe_subject}_{date.today().isoformat()}.xlsx"

    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/current
# ==============================
@export_bp.route("/current", methods=["GET"])
@jwt_required()
def export_current_session():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    today_str = date.today().isoformat()

    sessions = [
        s for s in _get_all_docs('sessions', [('doctor_id', '==', current_user_id)])
        if s.get('start_time', '')[:10] == today_str
    ]
    if not sessions:
        return jsonify({"success": False, "message": "لا توجد جلسة مفتوحة اليوم"}), 404

    latest = sorted(sessions, key=lambda x: x.get('start_time', ''), reverse=True)[0]
    return export_attendance(latest['_id'])


# ==============================
# GET /export/at-risk-word
# ==============================
@export_bp.route("/at-risk-word", methods=["GET"])
@jwt_required()
def export_at_risk_word():
    current_user_id = get_jwt_identity()
    subject_filter = request.args.get("subject", "").strip()

    filters = [('doctor_id', '==', current_user_id)]
    if subject_filter:
        filters.append(('subject_name', '==', subject_filter))

    all_records = [r for r in _get_all_docs('attendance', filters) if r.get('status') in ('present', 'absent')]
    students_map = {s['_id']: s for s in _get_all_docs('students')}

    from collections import defaultdict
    from itertools import groupby

    grouped = defaultdict(list)
    for r in all_records:
        grouped[(r['student_id'], r['subject_name'])].append(r)

    at_risk_list = []
    for (student_id, subject_name), records in grouped.items():
        sorted_recs = sorted(records, key=lambda r: r.get('week_number', 0))
        streak = max_streak = 0
        for rec in sorted_recs:
            if rec.get('status') == 'absent':
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        if max_streak >= 3:
            student = students_map.get(str(student_id), {})
            at_risk_list.append({
                "name": student.get('full_name', 'Unknown'),
                "level": student.get('level', 'Unknown'),
                "streak": max_streak,
                "subject": subject_name
            })

    at_risk_list.sort(key=lambda x: x["streak"], reverse=True)

    doc = Document()
    doc.add_heading('قائمة الطلاب في خطر', 0)
    p = doc.add_paragraph()
    p.add_run(f'تاريخ التقرير: {date.today().isoformat()}').bold = True
    if subject_filter:
        p2 = doc.add_paragraph()
        p2.add_run(f'المادة: {subject_filter}').bold = True

    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    hdr[0].text = 'مرات الغياب المتتالية'
    hdr[1].text = 'الفرقة/السنة'
    hdr[2].text = 'اسم المادة'
    hdr[3].text = 'اسم الطالب'

    for item in at_risk_list:
        row_cells = table.add_row().cells
        row_cells[0].text = str(item['streak'])
        row_cells[1].text = str(item['level'])
        row_cells[2].text = str(item['subject'])
        row_cells[3].text = str(item['name'])

    output = io.BytesIO()
    doc.save(output); output.seek(0)
    filename = f"At_Risk_Students_{date.today().isoformat()}.docx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/weekly-attendance
# ==============================
@export_bp.route("/weekly-attendance", methods=["GET"])
@jwt_required()
def export_weekly_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "").strip()
    week_number = request.args.get("week", type=int)

    if not subject_name or not week_number:
        return jsonify({"success": False, "message": "يجب تحديد المادة ورقم الأسبوع"}), 400
    if not (1 <= week_number <= 14):
        return jsonify({"success": False, "message": "رقم الأسبوع يجب أن يكون بين 1 و 14"}), 400

    all_students = sorted(_get_all_docs('students'), key=lambda s: s.get('full_name', ''))
    week_att = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name),
        ('week_number', '==', week_number)
    ])
    att_by_student = {r['student_id']: r for r in week_att}

    is_cancelled_week = bool(week_att) and all(r.get('status') == 'cancelled' for r in week_att)
    cancel_note = next((r.get('note', '') for r in week_att if r.get('note')), '') if is_cancelled_week else ''

    records = []
    for st in all_students:
        att = att_by_student.get(str(st['_id']), {})
        records.append({
            "name": st.get('full_name', ''),
            "status": att.get('status'),
            "note": att.get('note', '')
        })

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = f"Week {week_number}"
    ws.sheet_view.rightToLeft = True
    row = 1

    title_cell = ws.cell(row=row, column=1, value=f"{subject_name} — Week {week_number}")
    _apply_cell_style(title_cell, font=_title_font, align=Alignment(horizontal='center'))
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1

    date_cell = ws.cell(row=row, column=1, value=f"Exported: {date.today().isoformat()}")
    _apply_cell_style(date_cell, font=_subtitle_font, align=Alignment(horizontal='center'))
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1

    if is_cancelled_week:
        c = ws.cell(row=row, column=1, value=f"LECTURE CANCELLED — {cancel_note}")
        _apply_cell_style(c, font=Font(name='Cairo', bold=True, size=12, color='FF0000'),
                          align=Alignment(horizontal='center'),
                          fill=PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid'))
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=4); row += 1
    row += 1

    for col, header in enumerate(["#", "Student Name", "Status", "Note"], 1):
        c = ws.cell(row=row, column=col, value=header)
        _apply_cell_style(c, font=_header_font, fill=_header_fill, align=_header_align, border=_thin_border)
    row += 1

    for idx, r in enumerate(records, 1):
        status = r["status"] or "—"
        fill = _present_fill if status == 'present' else _absent_fill if status == 'absent' else _cancelled_fill if status == 'cancelled' else None
        c = ws.cell(row=row, column=1, value=idx); _apply_cell_style(c, font=_cell_font, align=_cell_align, border=_thin_border)
        c = ws.cell(row=row, column=2, value=r["name"]); _apply_cell_style(c, font=_cell_font, align=Alignment(horizontal='right', vertical='center'), border=_thin_border)
        c = ws.cell(row=row, column=3, value=_status_display.get(status, status)); _apply_cell_style(c, font=Font(name='Cairo', bold=True, size=11), align=_cell_align, fill=fill, border=_thin_border)
        c = ws.cell(row=row, column=4, value=r.get('note', '')); _apply_cell_style(c, font=_cell_font, align=Alignment(horizontal='right', vertical='center', wrap_text=True), border=_thin_border)
        row += 1

    row += 1
    present_count = sum(1 for r in records if r["status"] == 'present')
    absent_count  = sum(1 for r in records if r["status"] == 'absent')
    cancelled_count = sum(1 for r in records if r["status"] == 'cancelled')
    ws.cell(row=row, column=1, value="Summary:").font = Font(name='Cairo', bold=True, size=11)
    ws.cell(row=row, column=2, value=f"Present: {present_count}  |  Absent: {absent_count}  |  Cancelled: {cancelled_count}  |  Total: {len(records)}").font = _cell_font

    ws.column_dimensions['A'].width = 6; ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 15; ws.column_dimensions['D'].width = 40

    output = io.BytesIO(); wb.save(output); output.seek(0)
    export_type = "Cancelled" if is_cancelled_week else "Attendance"
    safe_subject = subject_name.replace(" ", "-")
    filename = f"{safe_subject}_W{week_number}_{export_type}_{date.today().isoformat()}.xlsx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)


# ==============================
# GET /export/weekly-attendance/full
# ==============================
@export_bp.route("/weekly-attendance/full", methods=["GET"])
@jwt_required()
def export_full_attendance():
    claims = get_jwt()
    if claims.get("role") not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    current_user_id = get_jwt_identity()
    subject_name = request.args.get("subject", "").strip()
    if not subject_name:
        return jsonify({"success": False, "message": "يجب تحديد المادة"}), 400

    students = sorted(_get_all_docs('students'), key=lambda s: s.get('full_name', ''))
    raw_records = _get_all_docs('attendance', [
        ('doctor_id', '==', current_user_id),
        ('subject_name', '==', subject_name)
    ])

    att_map = {}
    for r in raw_records:
        sid = str(r['student_id'])
        if sid not in att_map:
            att_map[sid] = {}
        att_map[sid][r['week_number']] = r['status']

    hdr_font  = Font(name='Cairo', bold=True, size=12, color='FFFFFF')
    hdr_fill  = PatternFill(start_color='1A1A2E', end_color='1A1A2E', fill_type='solid')
    hdr_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    thin_bdr  = Border(
        left=Side(style='thin', color='CCCCCC'), right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),  bottom=Side(style='thin', color='CCCCCC')
    )
    cell_font  = Font(name='Cairo', size=11)
    cell_align = Alignment(horizontal='center', vertical='center')
    name_align = Alignment(horizontal='right', vertical='center')
    GREEN_FILL  = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    RED_FILL    = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    YELLOW_FILL = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "الحضور"
    ws.sheet_view.rightToLeft = True

    headers = ["اسم الطالب", "الفرقة", "المادة", "نسبة الحضور\nفي 14 أسبوع"] + [f"الأسبوع {w}" for w in range(1, 15)]
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = hdr_font; cell.fill = hdr_fill; cell.alignment = hdr_align; cell.border = thin_bdr
    ws.freeze_panes = "A2"

    for row_idx, student in enumerate(students, 2):
        sid = str(student['_id'])
        weeks_data = att_map.get(sid, {})
        scheduled = sum(1 for w in range(1, 15) if weeks_data.get(w) in ("present", "absent"))
        present_w  = sum(1 for w in range(1, 15) if weeks_data.get(w) == "present")
        pct = round(present_w / scheduled * 100, 2) if scheduled > 0 else None
        pct_display = f"{pct:.2f}%" if pct is not None else "—"

        c = ws.cell(row=row_idx, column=1, value=student.get('full_name', '—'))
        c.font = Font(name='Cairo', bold=True, size=11); c.alignment = name_align; c.border = thin_bdr

        c = ws.cell(row=row_idx, column=2, value=student.get('level', '—'))
        c.font = cell_font; c.alignment = cell_align; c.border = thin_bdr

        c = ws.cell(row=row_idx, column=3, value=subject_name)
        c.font = cell_font; c.alignment = cell_align; c.border = thin_bdr

        pct_color = '006100' if (pct is not None and pct >= 75) else ('9C0006' if pct is not None else '555555')
        c = ws.cell(row=row_idx, column=4, value=pct_display)
        c.font = Font(name='Cairo', bold=True, size=11, color=pct_color)
        c.alignment = cell_align; c.border = thin_bdr

        for w in range(1, 15):
            status = weeks_data.get(w)
            if status == "present":
                val, fill, fnt = "✓", GREEN_FILL,  Font(name='Cairo', bold=True, size=11, color='006100')
            elif status == "absent":
                val, fill, fnt = "✗", RED_FILL,    Font(name='Cairo', bold=True, size=11, color='9C0006')
            elif status == "cancelled":
                val, fill, fnt = "ملغية", YELLOW_FILL, Font(name='Cairo', bold=True, size=10, color='7B5800')
            else:
                val, fill, fnt = "—", None, Font(name='Cairo', size=10, color='AAAAAA')
            c = ws.cell(row=row_idx, column=w + 4, value=val)
            c.font = fnt; c.alignment = cell_align; c.border = thin_bdr
            if fill: c.fill = fill

    ws.column_dimensions['A'].width = 32; ws.column_dimensions['B'].width = 12
    ws.column_dimensions['C'].width = 22; ws.column_dimensions['D'].width = 16
    for w in range(1, 15):
        ws.column_dimensions[openpyxl.utils.get_column_letter(w + 4)].width = 9
    ws.row_dimensions[1].height = 36

    output = io.BytesIO(); wb.save(output); output.seek(0)
    safe_subject = "".join(ch if ch.isalnum() or ch in (" ", "_", "-") else "_" for ch in subject_name).strip().replace(" ", "_") or "Attendance"
    filename = f"attendance_{safe_subject}_{date.today().isoformat()}.xlsx"
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name=filename)
```

## backend/routes/gate.py
- **Description:** Source code and definitions for `backend/routes/gate.py`.

```python
"""
Flask Blueprint — Gate System (Firebase)
==============================
Endpoints:
  GET/POST /gate/scan?card_id=XXXXXXXX  — NodeMCU hardware endpoint (no JWT)
  GET      /gate/my-attendance           — Student's 14-week gate grid
  GET      /gate/check-today?student_id= — Returns {entered_today: bool}
  GET      /gate/violations?session_id=  — Live session violations
"""

import logging
from datetime import date, datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from google.cloud.firestore_v1 import FieldFilter

import time
import threading

# Caching for ultra-low latency & concurrency control
GATE_DEBOUNCE_CACHE = {}
gate_lock = threading.Lock()

from config import db
from utils.gate_helpers import (
    get_week_number,
    get_day_name,
    is_valid_entry,
    check_gate_today,
)

logger = logging.getLogger(__name__)

gate_bp = Blueprint("gate", __name__)

DAY_ORDER = ["السبت", "الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس"]


# ── 1. GET/POST /gate/scan ────────────────────────────────────────────────────
@gate_bp.route("/scan", methods=["GET", "POST"])
def scan():
    card_id = request.args.get("card_id") or request.form.get("card_id")
    if not card_id:
        return jsonify({"status": "error", "open_gate": False, "message": "no_card_id"}), 400

    now_ts = time.time()
    
    # Ultra-low latency debounce (Anti-spam / Concurrency)
    with gate_lock:
        last_scan = GATE_DEBOUNCE_CACHE.get(card_id, 0)
        if now_ts - last_scan < 3.0: # 3 seconds debounce
            return jsonify({"status": "error", "open_gate": False, "message": "too_fast_spam"}), 429
        GATE_DEBOUNCE_CACHE[card_id] = now_ts

    today = date.today()
    valid, reason = is_valid_entry(today)
    if not valid:
        return jsonify({"status": "error", "open_gate": False, "message": reason})

    week_number = get_week_number(today)
    day_name    = get_day_name(today)
    today_str   = today.isoformat()

    try:
        # Find student by card_id
        docs = list(
            db.collection('students')
              .where(filter=FieldFilter('nfc_card_id', '==', card_id))
              .limit(1).stream()
        )

        if not docs:
            # Unknown card — log and deny
            db.collection('gate_attendance').add({
                "card_id": card_id,
                "week_number": week_number,
                "day_name": day_name,
                "entry_date": today_str,
                "status": "invalid",
                "entry_time": datetime.utcnow().isoformat()
            })
            logger.warning(f"[GATE] Unknown card scanned: {card_id}")
            return jsonify({"status": "error", "open_gate": False, "message": "unknown_card"})

        student_doc  = docs[0]
        student      = student_doc.to_dict()
        student_id   = student_doc.id
        student_name = student.get("full_name", "")

        # Check duplicate scan today
        existing = list(
            db.collection('gate_attendance')
              .where(filter=FieldFilter('student_id', '==', student_id))
              .where(filter=FieldFilter('entry_date', '==', today_str))
              .where(filter=FieldFilter('status', '==', 'valid'))
              .limit(1).stream()
        )
        if existing:
            logger.info(f"[GATE] Duplicate scan ignored for {student_name}")
            return jsonify({
                "status": "ok",
                "open_gate": True,
                "message": "already_recorded",
                "student_name": student_name,
                "week": week_number,
                "day": day_name,
            })

        # First scan — record entry
        db.collection('gate_attendance').add({
            "card_id": card_id,
            "student_id": student_id,
            "student_name": student_name,
            "week_number": week_number,
            "day_name": day_name,
            "entry_date": today_str,
            "status": "valid",
            "entry_time": datetime.utcnow().isoformat()
        })
        logger.info(f"[GATE] Entry recorded: {student_name} | W{week_number} {day_name}")
        return jsonify({
            "status": "ok",
            "open_gate": True,
            "message": "recorded",
            "student_name": student_name,
            "week": week_number,
            "day": day_name,
        })

    except Exception as e:
        logger.error(f"[GATE ERROR] scan: {e}")
        return jsonify({"status": "error", "open_gate": False, "message": "server_error"}), 500


# ── 2. GET /gate/my-attendance ────────────────────────────────────────────────
@gate_bp.route("/my-attendance", methods=["GET"])
@jwt_required()
def my_attendance():
    student_id = get_jwt_identity()

    try:
        att_docs = db.collection('gate_attendance')\
                     .where(filter=FieldFilter('student_id', '==', str(student_id)))\
                     .where(filter=FieldFilter('status', '==', 'valid'))\
                     .stream()

        present = set()
        for doc in att_docs:
            d = doc.to_dict()
            present.add((d.get('week_number'), d.get('day_name')))

        weeks = [
            {
                "week_number": w,
                "days": {day: ((w, day) in present) for day in DAY_ORDER},
            }
            for w in range(1, 15)
        ]

        student_doc = db.collection('students').document(str(student_id)).get()
        student_name = student_doc.to_dict().get('full_name', '') if student_doc.exists else ''

    except Exception as e:
        logger.error(f"[GATE ERROR] my_attendance: {e}")
        return jsonify({"error": "server_error"}), 500

    return jsonify({"student_name": student_name, "weeks": weeks})


# ── 3. GET /gate/check-today ──────────────────────────────────────────────────
@gate_bp.route("/check-today", methods=["GET"])
@jwt_required()
def check_today():
    student_id = request.args.get("student_id", "")
    if not student_id:
        # Fall back to JWT identity
        student_id = get_jwt_identity()

    try:
        entered = check_gate_today(str(student_id))
    except Exception as e:
        logger.error(f"[GATE ERROR] check_today: {e}")
        return jsonify({"error": "server_error"}), 500

    return jsonify({"entered_today": entered})


# ── 4. GET /gate/violations ───────────────────────────────────────────────────
@gate_bp.route("/violations", methods=["GET"])
@jwt_required()
def get_violations():
    session_id = request.args.get("session_id", "")
    if not session_id:
        return jsonify({"error": "missing session_id"}), 400

    try:
        docs = db.collection('gate_violations')\
                 .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                 .stream()

        violations = []
        for doc in docs:
            d = doc.to_dict()
            attempt_time = d.get('attempt_time', '')
            # Format to HH:MM if ISO string
            if len(attempt_time) >= 16:
                attempt_time = attempt_time[11:16]
            violations.append({
                "student_id":   d.get('student_id'),
                "student_name": d.get('student_name'),
                "attempt_time": attempt_time
            })

        violations.sort(key=lambda x: x['attempt_time'], reverse=True)
        return jsonify(violations)

    except Exception as e:
        logger.error(f"[GATE ERROR] get_violations: {e}")
        return jsonify({"error": "server_error"}), 500
```

## backend/routes/nfc.py
- **Description:** Source code and definitions for `backend/routes/nfc.py`.

```python
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from models.attendance import record_attendance

nfc_bp = Blueprint("nfc", __name__)

@nfc_bp.route("/scan", methods=["POST"])
@jwt_required()
def scan():
    claims = get_jwt()
    role = claims.get("role")

    if role not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    data = request.get_json()

    nfc_uid = data.get("nfc_uid")
    session_id = data.get("session_id")

    if not nfc_uid or not session_id:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400

    result = record_attendance(nfc_uid, session_id)

    status_code = result.pop("http_status", 200 if result.get("success") else 409)
    return jsonify(result), status_code
```

## backend/routes/password_reset.py
- **Description:** Source code and definitions for `backend/routes/password_reset.py`.

```python
"""
==========================================
Mushref System -- Password Reset Routes (Firebase)
==========================================
"""

from flask import Blueprint, request, jsonify
from config import db
from google.cloud.firestore_v1 import FieldFilter
import hashlib
import secrets
import uuid
import logging
import traceback
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

logger = logging.getLogger(__name__)

password_reset_bp = Blueprint("password_reset", __name__)


def generate_otp(length=6):
    return ''.join([str(secrets.randbelow(10)) for _ in range(length)])

def hash_otp(otp):
    return hashlib.sha256(otp.encode('utf-8')).hexdigest()

def generate_reset_token():
    return str(uuid.uuid4())


def find_account_by_email(email):
    """Search users then students collections by email."""
    # Users (doctors/admins)
    docs = list(db.collection('doctors').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if docs:
        u = docs[0].to_dict()
        return {
            "id": docs[0].id,
            "full_name": u.get('full_name', 'مستخدم'),
            "email": u.get('email', ''),
            "account_type": "user"
        }

    # Students
    docs = list(db.collection('students').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if docs:
        s = docs[0].to_dict()
        return {
            "id": docs[0].id,
            "full_name": s.get('full_name', 'طالب'),
            "email": s.get('email', ''),
            "account_type": "student"
        }

    return None


def send_otp_email(email, otp, user_name):
    from config import Config
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    from email.header import Header

    subject = "Mushref -- Verification Code"
    body_html = f"""
    <div dir="rtl" style="font-family: Arial; max-width: 500px; padding: 30px; background: #0a0f1e; color: #f0f4ff; border-radius: 16px;">
        <h2 style="color: #22d3ee;">Mushref</h2>
        <p>Hello <strong>{user_name}</strong>,</p>
        <p>Your verification code:</p>
        <div style="font-size: 36px; font-weight: 900; letter-spacing: 8px; color: #22d3ee;">{otp}</div>
        <p style="color: #f87171;">Valid for 5 minutes only.</p>
    </div>
    """

    if not Config.EMAIL_HOST or not Config.EMAIL_USER:
        print(f"\n{'='*50}\n  OTP SIMULATION\n  To: {email}\n  OTP: {otp}\n{'='*50}\n")
        return True

    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = Header(subject, 'utf-8')
        msg['From'] = Config.EMAIL_USER
        msg['To'] = email
        msg.attach(MIMEText(body_html, 'html', 'utf-8'))
        server = smtplib.SMTP(Config.EMAIL_HOST, Config.EMAIL_PORT, timeout=15)
        server.starttls()
        server.login(Config.EMAIL_USER, Config.EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        logger.error(f"[OTP EMAIL ERROR] {e}")
        return False


def send_otp_sms(phone, otp, user_name):
    from config import Config
    if not getattr(Config, 'TWILIO_ACCOUNT_SID', None):
        print(f"\n  OTP SMS SIMULATION\n  To: {phone}\n  OTP: {otp}\n")
        return True
    try:
        from twilio.rest import Client
        client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
        client.messages.create(
            body=f"Your Mushref code: {otp} — Valid 5 minutes.",
            from_=Config.TWILIO_PHONE_NUMBER, to=phone
        )
        return True
    except Exception as e:
        logger.error(f"[OTP SMS ERROR] {e}")
        return False


def send_otp_whatsapp(phone, otp, user_name):
    from config import Config
    if not getattr(Config, 'TWILIO_ACCOUNT_SID', None):
        print(f"\n  OTP WHATSAPP SIMULATION\n  To: {phone}\n  OTP: {otp}\n")
        return True
    try:
        from twilio.rest import Client
        client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
        client.messages.create(
            body=f"Hello {user_name}, your Mushref code: *{otp}* — Valid 5 minutes.",
            from_=f"whatsapp:{Config.TWILIO_WHATSAPP_NUMBER}",
            to=f"whatsapp:{phone}"
        )
        return True
    except Exception as e:
        logger.error(f"[OTP WHATSAPP ERROR] {e}")
        return False


OTP_PROVIDERS = {'email': send_otp_email, 'sms': send_otp_sms, 'whatsapp': send_otp_whatsapp}


# ==========================================
# POST /auth/forgot-password
# ==========================================
@password_reset_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        delivery_method = data.get("delivery_method", "email").strip().lower()
        phone = data.get("phone", "").strip()

        if not email:
            return jsonify({"success": False, "message": "Email is required"}), 400
        if delivery_method not in ('email', 'sms', 'whatsapp'):
            return jsonify({"success": False, "message": "Invalid delivery method"}), 400
        if delivery_method in ('sms', 'whatsapp') and not phone:
            return jsonify({"success": False, "message": "Phone number is required"}), 400

        account = find_account_by_email(email)
        if not account:
            return jsonify({"success": False, "message": "No account found with this email"}), 404

        # Rate limiting: max 3 requests per 15 minutes
        cutoff = (datetime.utcnow() - timedelta(minutes=15)).isoformat()
        recent_docs = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('account_id', '==', account['id']))
            .where(filter=FieldFilter('created_at', '>=', cutoff))
            .stream()
        )
        if len(recent_docs) >= 3:
            return jsonify({"success": False, "message": "Too many requests. Try again in 15 minutes."}), 429

        # Generate & store OTP
        otp = generate_otp(6)
        expires_at = (datetime.utcnow() + timedelta(minutes=5)).isoformat()

        db.collection('password_resets').add({
            "account_id": account['id'],
            "account_type": account['account_type'],
            "otp_hash": hash_otp(otp),
            "delivery_method": delivery_method,
            "expires_at": expires_at,
            "created_at": datetime.utcnow().isoformat(),
            "used": False,
            "attempts": 0,
            "reset_token": None
        })

        # Send OTP
        provider = OTP_PROVIDERS.get(delivery_method)
        sent = provider(account["email"] if delivery_method == 'email' else phone, otp, account["full_name"])
        if not sent:
            return jsonify({"success": False, "message": "Failed to send verification code."}), 500

        method_names = {'email': 'Email', 'sms': 'SMS', 'whatsapp': 'WhatsApp'}
        return jsonify({
            "success": True,
            "message": f"Verification code sent via {method_names.get(delivery_method)}",
            "email": email
        }), 200

    except Exception as e:
        logger.error(f"[FORGOT PASSWORD ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500


# ==========================================
# POST /auth/verify-otp
# ==========================================
@password_reset_bp.route("/verify-otp", methods=["POST"])
def verify_otp():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        otp_input = data.get("otp", "").strip()

        if not email or not otp_input:
            return jsonify({"success": False, "message": "Email and OTP are required"}), 400

        account = find_account_by_email(email)
        if not account:
            return jsonify({"success": False, "message": "Account not found"}), 404

        now = datetime.utcnow().isoformat()

        # Find latest unused unexpired OTP
        resets = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('account_id', '==', account['id']))
            .where(filter=FieldFilter('used', '==', False))
            .stream()
        )
        # Filter expired manually (Firestore string comparison works for ISO dates)
        valid_resets = [
            r for r in resets
            if r.to_dict().get('expires_at', '') > now
        ]
        if not valid_resets:
            return jsonify({"success": False, "message": "No valid verification code found. Request a new one."}), 404

        # Get the latest one
        latest = sorted(valid_resets, key=lambda r: r.to_dict().get('created_at', ''), reverse=True)[0]
        reset_data = latest.to_dict()
        reset_ref = latest.reference

        if reset_data.get('attempts', 0) >= 5:
            reset_ref.update({"used": True})
            return jsonify({"success": False, "message": "Max attempts exceeded. Request a new code."}), 429

        # Increment attempts
        reset_ref.update({"attempts": reset_data.get('attempts', 0) + 1})

        # Verify hash
        if hash_otp(otp_input) != reset_data.get('otp_hash'):
            remaining = 5 - (reset_data.get('attempts', 0) + 1)
            return jsonify({"success": False, "message": f"Invalid code. {remaining} attempt(s) remaining."}), 400

        # Generate reset token
        reset_token = generate_reset_token()
        reset_ref.update({"reset_token": reset_token})

        return jsonify({
            "success": True,
            "reset_token": reset_token,
            "message": "Verified successfully! You can now set a new password."
        }), 200

    except Exception as e:
        logger.error(f"[VERIFY OTP ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500


# ==========================================
# POST /auth/reset-password
# ==========================================
@password_reset_bp.route("/reset-password", methods=["POST"])
def reset_password():
    try:
        data = request.get_json()
        reset_token = data.get("reset_token", "").strip()
        new_password = data.get("new_password", "").strip()

        if not reset_token or not new_password:
            return jsonify({"success": False, "message": "Missing data"}), 400
        if len(new_password) < 3:
            return jsonify({"success": False, "message": "Password must be at least 3 characters"}), 400

        # Find reset record by token
        docs = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('reset_token', '==', reset_token))
            .where(filter=FieldFilter('used', '==', False))
            .stream()
        )
        if not docs:
            return jsonify({"success": False, "message": "Invalid or expired reset link"}), 404

        reset_doc = docs[0]
        reset_data = reset_doc.to_dict()

        # Check expiry (with 10 extra minutes grace)
        expires = reset_data.get('expires_at', '')
        grace = (datetime.utcnow() - timedelta(minutes=10)).isoformat()
        if expires < grace:
            return jsonify({"success": False, "message": "Invalid or expired reset link"}), 404

        account_id = reset_data.get('account_id')
        account_type = reset_data.get('account_type')
        hashed_pw = generate_password_hash(new_password)

        if account_type == 'user':
            db.collection('doctors').document(str(account_id)).update({"password_hash": hashed_pw})
        else:
            db.collection('students').document(str(account_id)).update({"password_hash": hashed_pw})

        # Invalidate token
        reset_doc.reference.update({"used": True})
        # Invalidate all other pending resets for this account
        all_resets = db.collection('password_resets')\
                       .where(filter=FieldFilter('account_id', '==', account_id))\
                       .where(filter=FieldFilter('used', '==', False)).stream()
        for r in all_resets:
            r.reference.update({"used": True})

        return jsonify({"success": True, "message": "Password changed successfully! You can now log in."}), 200

    except Exception as e:
        logger.error(f"[RESET PASSWORD ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500
```

## backend/scripts/add_unique_constraint.py
- **Description:** Source code and definitions for `backend/scripts/add_unique_constraint.py`.

```python
"""
==========================================
Migration: Add UNIQUE constraint on attendance_records
==========================================
This script safely adds a UNIQUE KEY (student_id, session_id) 
to prevent duplicate attendance records.

BEFORE running this script:
  1. Check for existing duplicates (the script does this automatically)
  2. If duplicates exist, the script will clean them up first
  3. Then it adds the constraint

Usage: python scripts/add_unique_constraint.py
==========================================
"""

import mysql.connector
import os
import sys

def get_db():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        port=int(os.environ.get('DB_PORT', 3306)),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', ''),
        database=os.environ.get('DB_NAME', 'mushref_db'),
        charset='utf8mb4',
        collation='utf8mb4_unicode_ci'
    )

def main():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    print("=" * 50)
    print("Migration: Add UNIQUE constraint to attendance_records")
    print("=" * 50)

    # Step 1: Check for existing duplicates
    print("\n[Step 1] Checking for duplicate records...")
    cursor.execute("""
        SELECT student_id, session_id, COUNT(*) as cnt
        FROM attendance_records
        GROUP BY student_id, session_id
        HAVING cnt > 1
    """)
    duplicates = cursor.fetchall()

    if duplicates:
        print(f"  ⚠️  Found {len(duplicates)} sets of duplicate records!")
        for dup in duplicates:
            print(f"     student_id={dup['student_id']}, session_id={dup['session_id']}, count={dup['cnt']}")

        # Step 2: Clean up duplicates — keep the earliest record
        print("\n[Step 2] Cleaning up duplicates (keeping earliest record)...")
        for dup in duplicates:
            cursor.execute("""
                DELETE a FROM attendance_records a
                INNER JOIN attendance_records b
                ON a.student_id = b.student_id
                AND a.session_id = b.session_id
                AND a.id > b.id
                WHERE a.student_id = %s AND a.session_id = %s
            """, (dup['student_id'], dup['session_id']))
            print(f"     Cleaned student_id={dup['student_id']}, session_id={dup['session_id']} → removed {cursor.rowcount} duplicates")
        db.commit()
        print("  ✅ Duplicates cleaned up successfully!")
    else:
        print("  ✅ No duplicate records found.")

    # Step 3: Check if constraint already exists
    print("\n[Step 3] Checking if constraint already exists...")
    cursor.execute("""
        SELECT CONSTRAINT_NAME FROM information_schema.TABLE_CONSTRAINTS
        WHERE TABLE_SCHEMA = %s
        AND TABLE_NAME = 'attendance_records'
        AND CONSTRAINT_TYPE = 'UNIQUE'
        AND CONSTRAINT_NAME = 'unique_student_session'
    """, (os.environ.get('DB_NAME', 'mushref_db'),))
    
    existing = cursor.fetchone()
    if existing:
        print("  ✅ Constraint already exists. Nothing to do.")
    else:
        # Step 4: Add the UNIQUE constraint
        print("\n[Step 4] Adding UNIQUE constraint...")
        try:
            cursor.execute("""
                ALTER TABLE attendance_records
                ADD UNIQUE KEY unique_student_session (student_id, session_id)
            """)
            db.commit()
            print("  ✅ UNIQUE constraint added successfully!")
        except Exception as e:
            print(f"  ❌ Error adding constraint: {e}")
            db.rollback()
            sys.exit(1)

    cursor.close()
    db.close()
    print("\n" + "=" * 50)
    print("Migration completed successfully! ✅")
    print("=" * 50)


if __name__ == "__main__":
    main()
```

## backend/scripts/cleanup_attendance.py
- **Description:** Source code and definitions for `backend/scripts/cleanup_attendance.py`.

```python
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
c = db.cursor()
c.execute("SET FOREIGN_KEY_CHECKS = 0")
c.execute("TRUNCATE TABLE attendance_records")
c.execute("TRUNCATE TABLE sessions")
c.execute("SET FOREIGN_KEY_CHECKS = 1")
db.commit()
print("Attendance wiped")
```

## backend/scripts/get_all_doctors.py
- **Description:** Source code and definitions for `backend/scripts/get_all_doctors.py`.

```python
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

cursor.execute("""
    SELECT u.name, u.email, u.password_hash, 
           GROUP_CONCAT(DISTINCT s.subject SEPARATOR '، ') as subjects
    FROM users u
    LEFT JOIN schedule s ON u.id = s.doctor_id
    WHERE u.role = 'doctor' AND u.email != 'doctor@ai.znu.edu.eg'
    GROUP BY u.id
    ORDER BY u.name
""")
doctors = cursor.fetchall()

print("قائمة الدكاترة والمعيدين (مستقلين بكلمات مرور خاصة):\\n")

for idx, doc in enumerate(doctors, 1):
    subjects = doc['subjects'] if doc['subjects'] else 'لا يوجد مواد مسجلة'
    subjects = subjects.replace(" (سكشن)", "")
    
    print(f"{idx}. {doc['name']}")
    print(f"   البريد: {doc['email']}")
    print(f"   كلمة المرور: {doc['password_hash']}")
    print(f"   المواد: {subjects}\\n")

cursor.close()
db.close()
```

## backend/scripts/get_doctors.py
- **Description:** Source code and definitions for `backend/scripts/get_doctors.py`.

```python
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)
cursor.execute("SELECT name, email FROM users WHERE role='doctor' ORDER BY id")
doctors = cursor.fetchall()

print("أسماء وحسابات الدكاترة والمعيدين:\n")
for idx, doc in enumerate(doctors, 1):
    print(f"{idx}. {doc['name']}")
    print(f"   البريد: {doc['email']}")
    print(f"   كلمة المرور: 123\n")

cursor.close()
db.close()
```

## backend/scripts/get_doctors_with_subjects.py
- **Description:** Source code and definitions for `backend/scripts/get_doctors_with_subjects.py`.

```python
import os
from migrate_real_schedule import lectures, DOCTOR_EMAILS

# Aggregate subjects per doctor
doc_subjects = {}
for subject, group, day, slot, hall, doc_name in lectures:
    if doc_name not in doc_subjects:
        doc_subjects[doc_name] = set()
    
    # Clean up subject names slightly for display
    clean_subj = subject.replace(" (سكشن)", "")
    doc_subjects[doc_name].add(clean_subj)

print("قائمة الدكاترة والمواد التي يدرسونها:\n")

for idx, doc_name in enumerate(sorted(doc_subjects.keys()), 1):
    prefix = DOCTOR_EMAILS.get(doc_name, f"doctor{idx}")
    email = f"{prefix}@ai.znu.edu.eg"
    subjects = "، ".join(sorted(doc_subjects[doc_name]))
    
    print(f"{idx}. {doc_name}")
    print(f"   البريد: {email}")
    print(f"   كلمة المرور: 123")
    print(f"   المواد: {subjects}\n")
    
```

## backend/scripts/get_schema.py
- **Description:** Source code and definitions for `backend/scripts/get_schema.py`.

```python
import mysql.connector
from config import Config

def get_schema():
    db = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    cursor = db.cursor()
    cursor.execute("DESCRIBE schedule")
    cols = cursor.fetchall()
    for col in cols:
        print(col)
    cursor.close()
    db.close()

if __name__ == "__main__":
    get_schema()
```

## backend/scripts/insert_real_students.py
- **Description:** Source code and definitions for `backend/scripts/insert_real_students.py`.

```python
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor()

# 1. إيقاف قيود المفاتيح الأجنبية مؤقتاً لتنظيف الجداول بسلاسة
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

# 2. حذف تقارير الحضور القديمة التي قد تكون مرتبطة بأي طلاب قدامى
cursor.execute("TRUNCATE TABLE attendance_records")

# 3. حذف الطلاب القدامى
cursor.execute("DELETE FROM users WHERE role = 'student'")

students_data = [
    ("مازن وجيه عبد الله", "29212024100622@ai.znu.edu.eg", "29212024100622@ai.znu.edu.eg", "29212024100622"),
    ("عمر محمد احمد احمد عبدالرحمن خلف", "29212024100606@ai.znu.edu.eg", "29212024100606@ai.znu.edu.eg", "29212024100606"),
    ("مازن محمود زهران", "29212024100621@ai.znu.edu.eg", "29212024100621@ai.znu.edu.eg", "29212024100621"),
    ("كريم محمود المغاوري عبدالرازق", "29212024100617@ai.znu.edu.eg", "29212024100617@ai.znu.edu.eg", "29212024100617"),
    ("محمد احمد محمد عثمان امام", "29212024100639@ai.znu.edu.eg", "29212024100639@ai.znu.edu.eg", "29212024100639"),
    ("محمد احمد محمدالورداني", "29212024100628@ai.znu.edu.eg", "29212024100628@ai.znu.edu.eg", "29212024100628"),
    ("يوسف محمود نصر السيد نصر", "29212024100732@ai.znu.edu.eg", "29212024100732@ai.znu.edu.eg", "29212024100732")
]

for name, email, _, uid in students_data:
    password = "123"
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role, nfc_uid) VALUES (%s, %s, %s, 'student', %s)",
        (name, email, password, uid)
    )

# 4. إعادة تفعيل قيود المفاتيح الأجنبية
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

db.commit()
print("تم إضافة الطلاب الـ 7 بنجاح!")
cursor.close()
db.close()
```

## backend/scripts/migrate_real_schedule.py
- **Description:** Source code and definitions for `backend/scripts/migrate_real_schedule.py`.

```python
import mysql.connector
import random
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

# تأمينات هيكل الجدول (كما فعلنا سابقاً)
try:
    cursor.execute("ALTER TABLE schedule ADD COLUMN doctor_name_text VARCHAR(150) DEFAULT NULL AFTER doctor_id")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule MODIFY COLUMN doctor_id INT NULL")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule ADD COLUMN slot_number TINYINT DEFAULT 1 AFTER day_of_week")
    db.commit()
except: pass

try:
    cursor.execute("ALTER TABLE schedule MODIFY COLUMN day_of_week ENUM('saturday','sunday','monday','tuesday','wednesday','thursday','friday') NOT NULL")
    db.commit()
except: pass

# حذف السجلات القديمة لتجنب التكرار
cursor.execute("DELETE FROM schedule")
db.commit()

cursor.execute("DELETE FROM users WHERE role = 'doctor' AND email != 'doctor@ai.znu.edu.eg'")
db.commit()

SLOT_TIMES = {
    1: ("09:00", "10:30"),
    2: ("10:30", "12:00"),
    3: ("12:15", "13:45"),
    4: ("13:45", "15:15"),
}

# (subject, group_name, day_of_week, slot_number, hall, doctor_name)
lectures = [
    # ════════════ السبت ════════════
    ("التسويق الرقمي", "4,5,6", "saturday", 1, "مدرج (201) هـ", "د. إسلام سامي"),
    ("شبكات الحاسب", "4,5,6", "saturday", 2, "مدرج (302) هـ", "أ.د إيهاب رشدى"),
    
    # ════════════ الأحد ════════════
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "5", "sunday", 1, "معمل 5 هـ", "م. عاصم مصطفى / م. محمود عطيه"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "6", "sunday", 1, "معمل 6 هـ", "م.م احمد حسام / م. شروق أسامة"),
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "6", "sunday", 2, "معمل 5 هـ", "م. عاصم مصطفى / م. محمود عطيه"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "5", "sunday", 2, "معمل 6 هـ", "م.م احمد حسام / م. شروق أسامة"),
    ("مقدمة في علوم البيانات وتحليلها", "4,5,6", "sunday", 3, "مدرج (302) هـ", "أ.م.د. أسامة شتا"),
    ("مقدمة في الذكاء الاصطناعي (سكشن)", "4", "sunday", 4, "معمل 1 هـ", "م. محمود عطيه / د. أميرة فوزي"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "5", "sunday", 4, "معمل 3 هـ", "م.م احمد حسام / م.م عمرو محمد"),

    # ════════════ الإثنين ════════════
    ("شبكات الحاسب (سكشن)", "5", "monday", 1, "معمل 4 هـ", "م. ساره طارق / م. ندى ناجي"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "6", "monday", 1, "معمل 2 هـ", "م.م محمد جمال / م.م هناء حمزة"),
    ("مقدمة في الذكاء الاصطناعي", "4,5,6", "monday", 2, "مدرج (202) هـ", "د. مي عبدالستار"),
    ("شبكات الحاسب (سكشن)", "4", "monday", 3, "معمل 4", "م. ساره طارق / م. ندى ناجي"),

    # ════════════ الثلاثاء ════════════
    ("تحليل وتصميم الخوارزميات", "4,5,6", "tuesday", 1, "مدرج (302) هـ", "د. مروه عبداللاه"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "4", "tuesday", 2, "معمل 2 هـ", "م.م محمد جمال / م.م محمد عماد"),
    ("شبكات الحاسب (سكشن)", "6", "tuesday", 2, "معمل 6 هـ", "م. ساره طارق / م. ندى ناجي"),
    ("ساعات مكتبية", "4", "tuesday", 3, "مكتبية", "د. مروه عبداللاه"),
    ("مقدمة في علوم البيانات وتحليلها (سكشن)", "5", "tuesday", 3, "معمل 2 هـ", "م.م محمد جمال / م.م محمد عماد"),

    # ════════════ الأربعاء ════════════
    ("هندسة البرمجيات (سكشن)", "4", "wednesday", 1, "معمل 6 هـ", "م. كريم احمد / م.م ريهام مدحت"),
    ("هندسة البرمجيات (سكشن)", "5", "wednesday", 1, "معمل 6 هـ", "م. كريم احمد / م. احمد يحيى"),
    ("هندسة البرمجيات", "4,5,6", "wednesday", 2, "مدرج (201) هـ", "د. إسلام سامي"),
    ("تحليل وتصميم الخوارزميات (سكشن)", "4", "wednesday", 3, "معمل 2 هـ", "م.م احمد حسام / م.م آلاء المر"),
    ("هندسة البرمجيات (سكشن)", "5", "wednesday", 4, "معمل 5 هـ", "م. احمد يحيى / م.م ريهام مدحت"),
]

# خريطة أسماء لتوليد إيميلات أنيقة
DOCTOR_EMAILS = {
    "د. إسلام سامي": "islam.samy",
    "أ.د إيهاب رشدى": "ehab.roshdy",
    "أ.م.د. أسامة شتا": "osama.sheta",
    "م. عاصم مصطفى": "assem.mostafa",
    "م. محمود عطيه": "mahmoud.attia",
    "م.م احمد حسام": "ahmed.hossam",
    "م. شروق أسامة": "shorouk.osama",
    "د. أميرة فوزي": "amira.fawzy",
    "م.م عمرو محمد": "amr.mohamed",
    "م. ساره طارق": "sara.tarek",
    "م. ندى ناجي": "nada.nagy",
    "م.م محمد جمال": "mohamed.gamal",
    "م.م هناء حمزة": "hanaa.hamza",
    "د. مي عبدالستار": "mai.abdelsattar",
    "د. مروه عبداللاه": "marwa.abdellah",
    "م.م محمد عماد": "mohamed.emad",
    "م. كريم احمد": "kareem.ahmed",
    "م.م ريهام مدحت": "reham.medhat",
    "م. احمد يحيى": "ahmed.yahia",
    "م.م آلاء المر": "alaa.elmor",
}

import random

unique_doctors = set()
for _, _, _, _, _, doc_str in lectures:
    for name in doc_str.split(" / "):
        unique_doctors.add(name.strip())

doctor_map = {}

for idx, doc_name in enumerate(sorted(unique_doctors), 1):
    prefix = DOCTOR_EMAILS.get(doc_name, f"doctor{idx}")
    email = f"{prefix}@ai.znu.edu.eg"
    password = str(random.randint(1000, 9999))
    
    cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
    row = cursor.fetchone()
    if row:
        doctor_map[doc_name] = row["id"]
        # تحديث الباسوورد
        cursor.execute("UPDATE users SET password_hash = %s WHERE id = %s", (password, row["id"]))
    else:
        cursor.execute("INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, 'doctor')", 
                       (doc_name, email, password))
        doctor_map[doc_name] = cursor.lastrowid

db.commit()

# إدراج الجدول مكرراً لكل دكتور مساهم في نفس السكشن
inserted = 0
for subject, group_name, day, slot, hall, doc_str in lectures:
    start_time, end_time = SLOT_TIMES[slot]
    for doc_name in doc_str.split(" / "):
        doc_name = doc_name.strip()
        doc_id = doctor_map[doc_name]
        cursor.execute("""
            INSERT INTO schedule
                (doctor_id, doctor_name_text, subject, group_name, day_of_week, slot_number, start_time, end_time, hall)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (doc_id, doc_name, subject, group_name, day, slot, start_time, end_time, hall))
        inserted += 1

db.commit()

cursor.close()
db.close()
print(f"✅ Success! Created {len(unique_doctors)} individual doctors and mapped {inserted} personal schedule slots.")
```

## backend/scripts/migrate_schedule.py
- **Description:** Source code and definitions for `backend/scripts/migrate_schedule.py`.

```python
"""
migrate_schedule.py
يضيف جدول schedule في قاعدة البيانات ويدرج بيانات تجريبية للدكتور الموجود.
شغّله مرة واحدة:  venv\Scripts\python.exe migrate_schedule.py
"""
import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
cursor = db.cursor(dictionary=True)

# ─── 1. إنشاء جدول schedule ───────────────────────────────────────────────
cursor.execute("""
CREATE TABLE IF NOT EXISTS schedule (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id    INT NOT NULL,
    subject      VARCHAR(100) NOT NULL,
    group_name   VARCHAR(50)  DEFAULT NULL,
    day_of_week  ENUM('sunday','monday','tuesday','wednesday','thursday',
                      'friday','saturday') NOT NULL,
    start_time   TIME NOT NULL,
    end_time     TIME NOT NULL,
    hall         VARCHAR(50)  DEFAULT NULL,
    FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
)
""")
db.commit()
print("✓ جدول schedule موجود (أو تم إنشاؤه)")

# ─── 2. اجلب id الدكتور الموجود ────────────────────────────────────────────
cursor.execute("SELECT id FROM users WHERE role='doctor' LIMIT 1")
doc = cursor.fetchone()
if not doc:
    print("✗ لا يوجد دكتور في قاعدة البيانات!")
    exit(1)

doctor_id = doc["id"]
print(f"✓ الدكتور id = {doctor_id}")

# ─── 3. هل يوجد بيانات بالفعل؟ ───────────────────────────────────────────
cursor.execute("SELECT COUNT(*) as cnt FROM schedule WHERE doctor_id=%s", (doctor_id,))
cnt = cursor.fetchone()["cnt"]
if cnt > 0:
    print(f"✓ يوجد بالفعل {cnt} محاضرات مسجّلة — لن نُضيف مجدداً")
    cursor.close()
    db.close()
    exit(0)

# ─── 4. إدراج بيانات تجريبية ───────────────────────────────────────────────
lectures = [
    # (subject, group_name, day_of_week, start_time, end_time, hall)
    ("برمجة متقدمة",        "A", "sunday",    "08:00", "10:00", "قاعة A1"),
    ("قواعد البيانات",      "A", "sunday",    "10:00", "12:00", "قاعة B2"),
    ("هندسة البرمجيات",    "A", "monday",    "08:00", "10:00", "قاعة A1"),
    ("شبكات الحاسب",       "A", "monday",    "10:00", "12:00", "قاعة C3"),
    ("ذكاء اصطناعي",       "A", "tuesday",   "09:00", "11:00", "قاعة D4"),
    ("أمن المعلومات",      "A", "wednesday", "08:00", "10:00", "قاعة A1"),
    ("برمجة متقدمة",        "B", "thursday",  "10:00", "12:00", "قاعة B2"),
]

cursor.executemany("""
    INSERT INTO schedule (doctor_id, subject, group_name, day_of_week,
                          start_time, end_time, hall)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
""", [(doctor_id, s, g, d, st, en, h) for s, g, d, st, en, h in lectures])
db.commit()
print(f"✓ تم إدراج {len(lectures)} محاضرات تجريبية")

cursor.close()
db.close()
```

## backend/scripts/restore_doctors.py
- **Description:** Source code and definitions for `backend/scripts/restore_doctors.py`.

```python
import mysql.connector
from config import Config

def restore_doctors():
    db = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    cursor = db.cursor()

    doctors = [
        ("أ.د إيهاب رشدى", "ehab.roshdy@ai.znu.edu.eg", "2275"),
        ("أ.م.د. أسامة شتا", "osama.sheta@ai.znu.edu.eg", "2686"),
        ("د. أميرة فوزي", "amira.fawzy@ai.znu.edu.eg", "3955"),
        ("د. إسلام سامي", "islam.samy@ai.znu.edu.eg", "8872"),
        ("د. مروه عبداللاه", "marwa.abdellah@ai.znu.edu.eg", "4862"),
        ("د. مي عبدالستار", "mai.abdelsattar@ai.znu.edu.eg", "4063"),
        ("م. احمد يحيى", "ahmed.yahia@ai.znu.edu.eg", "2106"),
        ("م. ساره طارق", "sara.tarek@ai.znu.edu.eg", "9982"),
        ("م. شروق أسامة", "shorouk.osama@ai.znu.edu.eg", "2204"),
        ("م. عاصم مصطفى", "assem.mostafa@ai.znu.edu.eg", "4753"),
        ("م. كريم احمد", "kareem.ahmed@ai.znu.edu.eg", "2154"),
        ("م. محمود عطيه", "mahmoud.attia@ai.znu.edu.eg", "2466"),
        ("م. ندى ناجي", "nada.nagy@ai.znu.edu.eg", "3491"),
        ("م.م آلاء المر", "alaa.elmor@ai.znu.edu.eg", "1485"),
        ("م.م احمد حسام", "ahmed.hossam@ai.znu.edu.eg", "3148"),
        ("م.م ريهام مدحت", "reham.medhat@ai.znu.edu.eg", "2696"),
        ("م.م عمرو محمد", "amr.mohamed@ai.znu.edu.eg", "8404"),
        ("م.م محمد جمال", "mohamed.gamal@ai.znu.edu.eg", "4680"),
        ("م.م محمد عماد", "mohamed.emad@ai.znu.edu.eg", "5598"),
        ("م.م هناء حمزة", "hanaa.hamza@ai.znu.edu.eg", "9972"),
        ("الأدمن", "doctor@ai.znu.edu.eg", "123")
    ]

    for name, email, password in doctors:
        # Check if user exists
        cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        if user:
            # Update password
            cursor.execute("UPDATE users SET password_hash = %s, name = %s WHERE email = %s", (password, name, email))
            print(f"Updated: {email}")
        else:
            # Insert new doctor
            cursor.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, 'doctor')",
                (name, email, password)
            )
            print(f"Inserted: {email}")

    db.commit()
    cursor.close()
    db.close()
    print("Done restoring doctors!")

if __name__ == "__main__":
    restore_doctors()
```

## backend/seeds/fix_all.py
- **Description:** Source code and definitions for `backend/seeds/fix_all.py`.

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db
from werkzeug.security import generate_password_hash

print("🔥 Fixing everything...")

# 1. حذف كل الداتا القديمة
for col in ['students','doctors','subjects','users','gate_attendance']:
    for doc in db.collection(col).stream():
        doc.reference.delete()
print("✅ Deleted all old data")

# 2. الدكاترة
doctors = [
    {"id":"1","email":"may.abdelstar@ai.znu.edu.eg","full_name":"د. مي عبدالستار","role":"doctor"},
    {"id":"2","email":"ihab.rushdy@ai.znu.edu.eg","full_name":"أ.د. إيهاب رشدي","role":"doctor"},
    {"id":"3","email":"islam.samy@ai.znu.edu.eg","full_name":"د. إسلام سامي","role":"doctor"},
    {"id":"4","email":"osama.sheta@ai.znu.edu.eg","full_name":"أ.م.د. أسامة شتا","role":"doctor"},
    {"id":"5","email":"marwa.abdallah@ai.znu.edu.eg","full_name":"د. مروة عبدالله","role":"doctor"},
]
for d in doctors:
    d["password_hash"] = generate_password_hash("doctor123")
    db.collection('doctors').document(d['id']).set(d)
    print(f"✅ Doctor: {d['full_name']}")

# 3. الطلاب — card_id و nfc_card_id الاتنين موجودين
students = [
    {"email":"ai.znu.edu.eg@29212024100622","full_name":"مازن وجيه عبد الله","card_id":"1816115419","nfc_card_id":"1816115419","student_uid":"29212024100622"},
    {"email":"ai.znu.edu.eg@29212024100606","full_name":"عمر محمد احمد عبدالرحمن خلف","card_id":"1916560869","nfc_card_id":"1916560869","student_uid":"29212024100606"},
    {"email":"ai.znu.edu.eg@29212024100621","full_name":"مازن محمود زهران","card_id":"2023424328","nfc_card_id":"2023424328","student_uid":"29212024100621"},
    {"email":"ai.znu.edu.eg@29212024100617","full_name":"كريم محمود المغاوري عبدالرازق","card_id":"2014445896","nfc_card_id":"2014445896","student_uid":"29212024100617"},
    {"email":"ai.znu.edu.eg@29212024100639","full_name":"محمد احمد محمد عثمان امام","card_id":"2136237019","nfc_card_id":"2136237019","student_uid":"29212024100639"},
    {"email":"ai.znu.edu.eg@29212024100628","full_name":"محمد احمد محمد الورداني","card_id":"2538772696","nfc_card_id":"2538772696","student_uid":"29212024100628"},
    {"email":"ai.znu.edu.eg@29212024100732","full_name":"يوسف محمود نصر السيد","card_id":"2555954388","nfc_card_id":"2555954388","student_uid":"29212024100732"},
]
for i, s in enumerate(students, 1):
    s["password_hash"] = generate_password_hash("123456")
    s["level"] = "الفرقة الثانية"
    s["department"] = "AI"
    db.collection('students').document(str(i)).set(s)
    print(f"✅ Student: {s['full_name']}")

# 4. المواد
subjects = [
    {"id":"1","subject_name":"Introduction Artificial intelligence","doctor_id":"1","doctor_email":"may.abdelstar@ai.znu.edu.eg","doctor_name":"د. مي عبدالستار","level":"الفرقة الثانية"},
    {"id":"2","subject_name":"Networks","doctor_id":"2","doctor_email":"ihab.rushdy@ai.znu.edu.eg","doctor_name":"أ.د. إيهاب رشدي","level":"الفرقة الثانية"},
    {"id":"3","subject_name":"software engineering","doctor_id":"3","doctor_email":"islam.samy@ai.znu.edu.eg","doctor_name":"د. إسلام سامي","level":"الفرقة الثانية"},
    {"id":"4","subject_name":"Digital Marketing","doctor_id":"3","doctor_email":"islam.samy@ai.znu.edu.eg","doctor_name":"د. إسلام سامي","level":"الفرقة الثانية"},
    {"id":"5","subject_name":"Data Science","doctor_id":"4","doctor_email":"osama.sheta@ai.znu.edu.eg","doctor_name":"أ.م.د. أسامة شتا","level":"الفرقة الثانية"},
    {"id":"6","subject_name":"Algorithm","doctor_id":"5","doctor_email":"marwa.abdallah@ai.znu.edu.eg","doctor_name":"د. مروة عبدالله","level":"الفرقة الثانية"},
]
for s in subjects:
    db.collection('subjects').document(s['id']).set(s)
    print(f"✅ {s['subject_name']} → {s['doctor_name']}")

print("\n🎉 ALL DONE! Ready for competition!")
```

## backend/seeds/fix_subjects.py
- **Description:** Source code and definitions for `backend/seeds/fix_subjects.py`.

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db

# ===== حذف المواد القديمة =====
print("Deleting old subjects...")
old_subjects = db.collection('subjects').stream()
for s in old_subjects:
    s.reference.delete()
    print(f"❌ Deleted: {s.id}")

# ===== المواد الصح =====
subjects = [
    {
        "id": "1",
        "subject_name": "Introduction Artificial intelligence",
        "doctor_id": "1",
        "doctor_name": "د. مي عبدالستار",
        "doctor_email": "may.abdelstar@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "2",
        "subject_name": "Networks",
        "doctor_id": "2",
        "doctor_name": "د. إيهاب رشدي",
        "doctor_email": "ihab.rushdy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "3",
        "subject_name": "software engineering",
        "doctor_id": "3",
        "doctor_name": "د. إسلام سامي",
        "doctor_email": "islam.samy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "4",
        "subject_name": "Digital Marketing",
        "doctor_id": "3",
        "doctor_name": "د. إسلام سامي",
        "doctor_email": "islam.samy@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "5",
        "subject_name": "Data Science",
        "doctor_id": "4",
        "doctor_name": "د. أسامة شتا",
        "doctor_email": "osama.sheta@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
    {
        "id": "6",
        "subject_name": "Algorithm",
        "doctor_id": "5",
        "doctor_name": "د. مروة عبدالله",
        "doctor_email": "marwa.abdallah@ai.znu.edu.eg",
        "level": "الفرقة الثانية"
    },
]

# ===== إضافة المواد =====
print("\nAdding subjects...")
for subject in subjects:
    db.collection('subjects').document(subject['id']).set(subject)
    print(f"✅ {subject['subject_name']} → {subject['doctor_name']}")

print("\n✅ Done!")
```

## backend/seeds/seed_doctors.py
- **Description:** Source code and definitions for `backend/seeds/seed_doctors.py`.

```python
import mysql.connector
from werkzeug.security import generate_password_hash

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# البيانات المستخرجة (اسم المستخدم، الاسم بالكامل، الإيميل، الباسورد)
doctors_data = [
    ('islam.samy', 'د. اسلام سامي', 'islam.samy@ai.znu.edu.eg', 'doctor123'),
    ('ihab.rushdy', 'أ.د. إيهاب رشدي', 'ihab.rushdy@ai.znu.edu.eg', 'doctor123'),
    ('may.abdelstar', 'د. مي عبدالستار', 'may.abdelstar@ai.znu.edu.eg', 'doctor123'),
    ('osama.sheta', 'أ.م.د. اسامة شتا', 'osama.sheta@ai.znu.edu.eg', 'doctor123'),
    ('marwa.abdallah', 'د. مروه عبداللاه', 'marwa.abdallah@ai.znu.edu.eg', 'doctor123')
]

try:
    # الاتصال بقاعدة البيانات
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database. Inserting doctors...")

    # جملة الإدخال (تحديد الـ role كـ 'doctor')
    insert_query = """
    INSERT INTO users (username, full_name, email, password_hash, role)
    VALUES (%s, %s, %s, %s, 'doctor')
    """

    count = 0
    for username, full_name, email, password in doctors_data:
        # تشفير الباسورد 
        hashed_pw = generate_password_hash(password)
        
        try:
            cursor.execute(insert_query, (username, full_name, email, hashed_pw))
            count += 1
            print(f"  -> Added: {full_name} (Username: {username})")
        except mysql.connector.IntegrityError:
            print(f"  -> Skipped: {full_name} (Already exists or duplicate email/username)")

    conn.commit()
    print(f"\n[SUCCESS] Successfully added {count} doctors to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
```

## backend/seeds/seed_firebase.py
- **Description:** Source code and definitions for `backend/seeds/seed_firebase.py`.

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db
from werkzeug.security import generate_password_hash

# ===== الدكاترة الـ 5 =====
doctors = [
    {"id": "1", "email": "may.abdelstar@ai.znu.edu.eg",
     "full_name": "د. مي عبدالستار", "role": "doctor", "password": "doctor123"},
    {"id": "2", "email": "ihab.rushdy@ai.znu.edu.eg",
     "full_name": "د. إيهاب رشدي", "role": "doctor", "password": "doctor123"},
    {"id": "3", "email": "islam.samy@ai.znu.edu.eg",
     "full_name": "د. إسلام سامي", "role": "doctor", "password": "doctor123"},
    {"id": "4", "email": "osama.sheta@ai.znu.edu.eg",
     "full_name": "د. أسامة شتا", "role": "doctor", "password": "doctor123"},
    {"id": "5", "email": "marwa.abdallah@ai.znu.edu.eg",
     "full_name": "د. مروة عبدالله", "role": "doctor", "password": "doctor123"},
]

# ===== الطلاب الـ 7 =====
students = [
    {"email": "ai.znu.edu.eg@29212024100622",
     "full_name": "مازن وجيه عبد الله",
     "password": "123456", "nfc_card_id": "1816115419"},
    {"email": "ai.znu.edu.eg@29212024100606",
     "full_name": "عمر محمد احمد عبدالرحمن خلف",
     "password": "123456", "nfc_card_id": "1916560869"},
    {"email": "ai.znu.edu.eg@29212024100621",
     "full_name": "مازن محمود زهران",
     "password": "123456", "nfc_card_id": "2023424328"},
    {"email": "ai.znu.edu.eg@29212024100617",
     "full_name": "كريم محمود المغاوري عبدالرازق",
     "password": "123456", "nfc_card_id": "2014445896"},
    {"email": "ai.znu.edu.eg@29212024100639",
     "full_name": "محمد احمد محمد عثمان امام",
     "password": "123456", "nfc_card_id": "2136237019"},
    {"email": "ai.znu.edu.eg@29212024100628",
     "full_name": "محمد احمد محمد الورداني",
     "password": "123456", "nfc_card_id": "2538772696"},
    {"email": "ai.znu.edu.eg@29212024100732",
     "full_name": "يوسف محمود نصر السيد",
     "password": "123456", "nfc_card_id": "2555954388"},
]

# ===== إضافة الدكاترة =====
print("Adding doctors...")
for doc in doctors:
    pw = doc.pop("password")
    doc["password_hash"] = generate_password_hash(pw)
    db.collection("doctors").document(doc["id"]).set(doc)
    print(f"✅ Doctor: {doc['email']}")

# ===== إضافة الطلاب =====
print("\nAdding students...")
for i, student in enumerate(students, 1):
    pw = student.pop("password")
    student["password_hash"] = generate_password_hash(pw)
    student["level"] = "الفرقة الثانية"
    db.collection("students").document(str(i)).set(student)
    print(f"✅ Student: {student['email']}")

print("\n✅ Done!")
```

## backend/seeds/seed_students.py
- **Description:** Source code and definitions for `backend/seeds/seed_students.py`.

```python
import mysql.connector
from werkzeug.security import generate_password_hash

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# البيانات المستخرجة (الاسم، الإيميل، الباسورد، رقم كارت NFC)
students_data = [
    ('1816115419', 'مازن وجيه عبد الله', 'ai.znu.edu.eg@29212024100622', '29212024100622', 'الفرقة الثانية', 'AI'),
    ('1916560869', 'عمر محمد احمد عبدالرحمن خلف', 'ai.znu.edu.eg@29212024100606', '29212024100606', 'الفرقة الثانية', 'AI'),
    ('2023424328', 'مازن محمود زهران', 'ai.znu.edu.eg@29212024100621', '29212024100621', 'الفرقة الثانية', 'AI'),
    ('2014445896', 'كريم محمود المغاوري عبدالرازق', 'ai.znu.edu.eg@29212024100617', '29212024100617', 'الفرقة الثانية', 'AI'),
    ('2136237019', 'محمد احمد محمد عثمان امام', 'ai.znu.edu.eg@29212024100639', '29212024100639', 'الفرقة الثانية', 'AI'),
    ('2538772696', 'محمد احمد محمد الورداني', 'ai.znu.edu.eg@29212024100628', '29212024100628', 'الفرقة الثانية', 'AI'),
    ('2555954388', 'يوسف محمود نصر السيد', 'ai.znu.edu.eg@29212024100732', '29212024100732', 'الفرقة الثانية', 'AI')
]

try:
    # الاتصال بقاعدة البيانات
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database. Inserting students...")

    # جملة الإدخال
    insert_query = """
    INSERT INTO students (student_uid, full_name, email, password_hash, level, department)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    count = 0
    for uid, name, email, password, level, dept in students_data:
        # تشفير الباسورد عشان نظام تسجيل الدخول يشتغل صح
        hashed_pw = generate_password_hash(password)
        
        try:
            cursor.execute(insert_query, (uid, name, email, hashed_pw, level, dept))
            count += 1
            print(f"  -> Added: {name}")
        except mysql.connector.IntegrityError:
            print(f"  -> Skipped: {name} (Already exists)")

    conn.commit()
    print(f"\n[SUCCESS] Successfully added {count} students to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
```

## backend/seeds/seed_subjects.py
- **Description:** Source code and definitions for `backend/seeds/seed_subjects.py`.

```python
import mysql.connector

# إعدادات قاعدة البيانات
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

# بيانات المواد والدكاترة (بناءً على الصورة)
subjects_data = {
    'د. اسلام سامي': ['software engineering', 'Digital Marketing'],
    'أ.د. إيهاب رشدي': ['Networks'],
    'د. مي عبدالستار': ['Introduction Artificial intelligence'],
    'أ.م.د. اسامة شتا': ['Data Science'],
    'د. مروه عبداللاه': ['Algorithm']
}

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("[+] Connected to database.")

    # 1. إنشاء جدول المواد (لو مش موجود) وربطه بجدول الدكاترة
    create_table_query = """
    CREATE TABLE IF NOT EXISTS subjects (
        id INT AUTO_INCREMENT PRIMARY KEY,
        subject_name VARCHAR(100) NOT NULL,
        doctor_id INT NOT NULL,
        FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """
    cursor.execute(create_table_query)
    print("[+] 'subjects' table is ready.")

    # 2. إدخال المواد وربطها بـ ID الدكتور
    count = 0
    for doctor_name, subjects in subjects_data.items():
        # البحث عن ID الدكتور بالاسم
        cursor.execute("SELECT id FROM users WHERE full_name = %s", (doctor_name,))
        result = cursor.fetchone()
        
        if result:
            doctor_id = result[0]
            for subject in subjects:
                # التأكد إن المادة مش متسجلة قبل كده لنفس الدكتور
                cursor.execute("SELECT id FROM subjects WHERE subject_name = %s AND doctor_id = %s", (subject, doctor_id))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO subjects (subject_name, doctor_id) VALUES (%s, %s)", (subject, doctor_id))
                    count += 1
                    print(f"  -> Added: '{subject}' for {doctor_name}")
                else:
                    print(f"  -> Skipped: '{subject}' (Already exists)")
        else:
            print(f"[-] Warning: Doctor '{doctor_name}' not found in the database!")

    conn.commit()
    print(f"\n[SUCCESS] Added {count} new subjects to the database!")

except mysql.connector.Error as err:
    print(f"[-] Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
```

## backend/seeds/update_card_ids.py
- **Description:** Source code and definitions for `backend/seeds/update_card_ids.py`.

```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db

# nfc_card_id  = قارئ البوابة (ESP)
# nfc_card_id_2 = قارئ المحاضرات (USB)
students = [
    {"doc_id": "1", "nfc_card_id": "3686285164",  "nfc_card_id_2": "1816115419"},  # مازن وجيه
    {"doc_id": "2", "nfc_card_id": "3848617074",  "nfc_card_id_2": "1916560869"},  # عمر محمد
    {"doc_id": "3", "nfc_card_id": "1208064888",  "nfc_card_id_2": "2023424328"},  # مازن محمود
    {"doc_id": "4", "nfc_card_id": "1208029816",  "nfc_card_id_2": "2014445896"},  # كريم
    {"doc_id": "5", "nfc_card_id": "3680719999",  "nfc_card_id_2": "2136237019"},  # محمد عثمان
    {"doc_id": "6", "nfc_card_id": "3633861271",  "nfc_card_id_2": "2538772696"},  # محمد الورداني
    {"doc_id": "7", "nfc_card_id": "3569637528",  "nfc_card_id_2": "2555954388"},  # يوسف
]

for s in students:
    db.collection("students").document(s["doc_id"]).update({
        "nfc_card_id":   s["nfc_card_id"],
        "nfc_card_id_2": s["nfc_card_id_2"]
    })
    print(f"✅ Updated student {s['doc_id']}: gate={s['nfc_card_id']} | lecture={s['nfc_card_id_2']}")

print("\n✅ Done!")
```

## backend/utils/__init__.py
- **Description:** Source code and definitions for `backend/utils/__init__.py`.

```python
# utils package
```

## backend/utils/gate_helpers.py
- **Description:** Source code and definitions for `backend/utils/gate_helpers.py`.

```python
"""
Shared utility functions for the Gate System (Firebase version).
"""
from datetime import date
from config import db
from google.cloud.firestore_v1 import FieldFilter

SEMESTER_START = date(2026, 4, 29)
SEMESTER_WEEKS = 14

STUDY_DAYS = {
    5: "السبت",
    6: "الأحد",
    0: "الاثنين",
    1: "الثلاثاء",
    2: "الأربعاء",
    3: "الخميس",
}


def get_week_number(entry_date: date) -> int:
    if entry_date < SEMESTER_START:
        return -1
    week = (entry_date - SEMESTER_START).days // 7 + 1
    return week if week <= SEMESTER_WEEKS else -1


def get_day_name(entry_date: date):
    return STUDY_DAYS.get(entry_date.weekday())


def is_valid_entry(entry_date: date):
    if get_week_number(entry_date) == -1:
        return False, "outside_semester"
    if get_day_name(entry_date) is None:
        return False, "friday"
    return True, "ok"


def check_gate_today(student_id: str) -> bool:
    """Check if a student passed the gate today (Firebase version)."""
    today_str = date.today().isoformat()
    try:
        docs = db.collection('gate_attendance')\
                 .where(filter=FieldFilter('student_id', '==', str(student_id)))\
                 .where(filter=FieldFilter('entry_date', '==', today_str))\
                 .where(filter=FieldFilter('status', '==', 'valid'))\
                 .limit(1).stream()
        return len(list(docs)) > 0
    except Exception:
        # If gate_attendance collection doesn't exist yet, allow entry
        return True
```

## docs/AI_SAFE_RULES.md
- **Description:** Source code and definitions for `docs/AI_SAFE_RULES.md`.

```markdown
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
```

## docs/AI_SYSTEM.md
- **Description:** Source code and definitions for `docs/AI_SYSTEM.md`.

```markdown
# AI_SYSTEM.md
# Mushref-System-11 — AI Engine Reference

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **File**: `backend/models/ai_engine.py`

---

## 1. SYSTEM OVERVIEW

The AI system in Mushref-System-11 is a **deterministic, non-learning, single-layer perceptron** used to predict the probability that a student is at risk of academic deprivation (being barred from exams due to excessive absence).

It does NOT use external ML frameworks (no TensorFlow, PyTorch, or scikit-learn).
It does NOT train or update weights dynamically.
It is entirely self-contained in 59 lines of pure Python.

---

## 2. MATHEMATICAL MODEL

### Architecture
```
Type:       Single-Layer Feed-Forward Perceptron
Activation: Sigmoid Function
Training:   None (weights are hardcoded)
Inference:  Per-student, on-demand
```

### Input Features

| Feature | Variable | Computation | Range |
|---|---|---|---|
| Absence Ratio | `absence_ratio` | `absences / total_sessions` | [0.0, 1.0] |
| Late Ratio | `late_ratio` | `lates / total_sessions` | [0.0, 1.0] |

### Weights (Hardcoded)

| Weight | Symbol | Value | Meaning |
|---|---|---|---|
| Absence Impact | `w1` | `6.8` | Absence is strongly predictive of deprivation |
| Late Impact | `w2` | `2.4` | Tardiness moderately increases risk |
| Bias | `bias` | `-4.0` | Baseline risk offset (model says "safe" by default) |

### Forward Pass Equation

```
z = (absence_ratio × 6.8) + (late_ratio × 2.4) + (-4.0)

risk_probability = sigmoid(z) = 1 / (1 + e^(-z))

risk_percentage = round(risk_probability × 100)
```

---

## 3. SIGMOID BEHAVIOR ANALYSIS

```
When absence_ratio = 0.0, late_ratio = 0.0:
  z = (0 × 6.8) + (0 × 2.4) - 4.0 = -4.0
  sigmoid(-4.0) = 0.018 → Risk: ~2%  (essentially zero risk)

When absence_ratio = 0.25 (1/4 sessions missed), late_ratio = 0.0:
  z = (0.25 × 6.8) - 4.0 = 1.7 - 4.0 = -2.3
  sigmoid(-2.3) = 0.091 → Risk: ~9%  (low risk)

When absence_ratio = 0.50 (half sessions missed), late_ratio = 0.0:
  z = (0.50 × 6.8) - 4.0 = 3.4 - 4.0 = -0.6
  sigmoid(-0.6) = 0.354 → Risk: ~35% (moderate risk, below warning threshold)

When absence_ratio = 0.75, late_ratio = 0.0:
  z = (0.75 × 6.8) - 4.0 = 5.1 - 4.0 = 1.1
  sigmoid(1.1) = 0.750 → Risk: ~75% (WARNING threshold crossed at 60%)

When absence_ratio = 1.0 (all sessions missed), late_ratio = 0.0:
  z = (1.0 × 6.8) - 4.0 = 2.8
  sigmoid(2.8) = 0.943 → Risk: ~94% (CRITICAL)

Threshold crossings:
  Risk >= 60%: z ≈ 0.405  → absence_ratio ≈ 0.65 (with no lates)
  Risk >= 85%: z ≈ 1.735  → absence_ratio ≈ 0.84 (with no lates)
```

---

## 4. DECISION THRESHOLDS

```python
if risk_pct >= 85:
    level = "critical"   # Immediate action: send warning notice
    
elif risk_pct >= 60:
    level = "warning"    # Monitor: unusual absence/late pattern

# risk_pct < 60 → Not included in output (safe students not shown)
```

---

## 5. INPUT DATA SOURCE

```python
# Called from: dashboard.py:get_ai_insights()

cursor.execute("""
    SELECT 
        st.id, 
        st.full_name as name,
        (SELECT COUNT(*) FROM sessions WHERE doctor_id = %s) as total_sessions,
        (SELECT COUNT(*) FROM attendance_records ar 
         JOIN sessions s ON ar.session_id = s.id 
         WHERE ar.student_id = st.id AND s.doctor_id = %s AND ar.status = 'late') as lates,
        (SELECT COUNT(*) FROM sessions WHERE doctor_id = %s) - 
        (SELECT COUNT(*) FROM attendance_records ar 
         JOIN sessions s ON ar.session_id = s.id 
         WHERE ar.student_id = st.id AND s.doctor_id = %s) as absences
    FROM students st
""", (doctor_id, doctor_id, doctor_id, doctor_id))
```

**⚠️ Critical Data Source Notes**:
1. `total_sessions` = ALL sessions by this doctor (not filtered per subject).
2. `absences` = total_sessions MINUS attended count (not from `attendance` manual table).
3. This uses the NFC `attendance_records` table, NOT the manual `attendance` table.
4. **N+1 problem**: Correlated subqueries execute per-student in MySQL. O(n) queries.
5. Students with `total_sessions = 0` are skipped to prevent division by zero.

---

## 6. OUTPUT FORMAT

```python
# Output from generate_insights():
[
  {
    "student": "Ahmed Mohamed",
    "risk": 92,                # Integer percentage
    "level": "critical",       # "critical" | "warning"
    "message": "الطالب Ahmed Mohamed لديه احتمالية خطيرة جداً (92%) للحرمان من المادة."
  },
  {
    "student": "Sara Ali",
    "risk": 67,
    "level": "warning",
    "message": "الطالب Sara Ali معرض للخطر بنسبة (67%)."
  }
]
# Sorted by risk descending (highest risk first)
# Only students with risk >= 60% are included
```

---

## 7. WEAKNESSES & LIMITATIONS

| Weakness | Severity | Impact |
|---|---|---|
| Hardcoded weights — not calibrated to real failure data | 🟠 HIGH | Risk predictions may not match actual deprivation outcomes |
| Uses ALL sessions (not per-subject) for total_sessions | 🟡 MEDIUM | A doctor with many subjects inflates absence calculations |
| Uses NFC attendance, not manual weekly attendance | 🟡 MEDIUM | If NFC is not used, all students show 0 attended → 100% risk |
| N+1 correlated subqueries | 🟠 HIGH | Slow at scale (e.g., 500+ students) |
| No persistence of predictions | 🟢 LOW | Predictions recalculated on every API call |
| No subject-level isolation | 🟡 MEDIUM | Mixing absences across subjects distorts prediction |
| Binary output (risk score only) — no confidence interval | 🟢 LOW | Acceptable for this use case |

---

## 8. FUTURE UPGRADE PATHS

### Option A: Calibrate Weights (Low Effort)
```python
# Change hardcoded weights based on historical data:
self.w1 = <empirically_derived_absence_weight>
self.w2 = <empirically_derived_late_weight>
self.bias = <empirically_derived_bias>
```

### Option B: Multi-Feature Perceptron (Medium Effort)
Add features: consecutive absence streak, subject-specific absence rate.
```python
z = (w1 * absence_ratio) + (w2 * late_ratio) + (w3 * consecutive_streak_ratio) + bias
```

### Option C: Per-Subject Analysis (Medium Effort)
Instead of one prediction per student across all subjects, generate predictions per (student, subject) pair.

### Option D: Logistic Regression with Training Data (High Effort)
Collect historical data: attendance records + actual deprivation outcomes → train proper model → serialize weights → load at startup.

### Option E: Replace with Rule-Based System
The manual attendance `check_consecutive_absence()` function in `dashboard.py` (3+ consecutive absences = at-risk) is already a deterministic rule-based alternative. This is more interpretable and currently also used by the system in parallel.

---

## 9. ACTIVATION FUNCTION REFERENCE

```python
import math

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

# Properties:
# sigmoid(-∞) → 0.0
# sigmoid(0)   → 0.5
# sigmoid(+∞) → 1.0
# Output always in (0.0, 1.0) — safe from overflow for typical z values
# For |z| > ~30, math.exp may overflow — currently not protected
```

**Edge case**: If `total_sessions = 0`, the function is bypassed (`continue`). This protects against `ZeroDivisionError`.
```

## docs/API_REFERENCE.md
- **Description:** Source code and definitions for `docs/API_REFERENCE.md`.

```markdown
# API_REFERENCE.md
# Mushref-System-11 — Complete API Reference

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Base URL**: `http://localhost:5000`
> **Auth Header**: `Authorization: Bearer <JWT_TOKEN>`

---

## AUTH ENDPOINTS (`/auth/*`)

### `POST /auth/login`
- **Auth**: None (public)
- **Handler**: `routes/auth.py:login()`
- **Request**:
  ```json
  {"email": "string", "password": "string", "role": "doctor|student"}
  ```
- **Response 200**:
  ```json
  {"success": true, "token": "JWT...", "role": "doctor", "name": "Full Name", "photo_url": null}
  ```
- **Response 401**: Invalid credentials
- **Response 403**: Role mismatch (account exists but different role)
- **Tables**: `users`, `students`
- **Flow**: Searches `users` table for doctor/admin OR `students` table for student → Verify Werkzeug hash → Issue JWT with `{role, name, account_type}` claims.

---

### `POST /auth/forgot-password`
- **Auth**: None (public)
- **Handler**: `routes/password_reset.py:forgot_password()`
- **Request**:
  ```json
  {"email": "string", "delivery_method": "email|sms|whatsapp", "phone": "+20..."}
  ```
- **Response 200**: OTP sent successfully
- **Response 429**: Rate-limited (3 requests per 15 minutes)
- **Tables**: `users`, `students`, `password_resets`
- **Flow**: Find account → Rate limit check → Generate 6-digit OTP → SHA-256 hash → Store in `password_resets` → Deliver via SMTP/Twilio.

---

### `POST /auth/verify-otp`
- **Auth**: None (public)
- **Request**:
  ```json
  {"email": "string", "otp": "123456"}
  ```
- **Response 200**:
  ```json
  {"success": true, "reset_token": "uuid-..."}
  ```
- **Tables**: `password_resets`
- **Flow**: Find account → Find latest unexpired OTP record → Check attempts (<= 5) → Verify SHA-256 hash → Issue UUID reset token.

---

### `POST /auth/reset-password`
- **Auth**: None (public)
- **Request**:
  ```json
  {"reset_token": "uuid-...", "new_password": "string"}
  ```
- **Response 200**: Password updated
- **Tables**: `password_resets`, `users` or `students`
- **Flow**: Find reset record by token → Verify not used + not expired → Hash new password → Update correct table (`users` or `students`) → Invalidate all pending resets for account.

---

## DASHBOARD ENDPOINTS — DOCTOR (`/dashboard/*`)

### `GET /dashboard/me`
- **Auth**: JWT required
- **Handler**: `dashboard.py:get_me()`
- **Response**:
  ```json
  {"id": 1, "name": "Dr. Name", "email": "...", "role": "doctor", "subjects": [{"name": "Math", "display": "Math — Level 2"}]}
  ```
- **Tables**: `users`, `subjects`

---

### `GET /dashboard/stats`
- **Auth**: JWT (Doctor)
- **Handler**: `dashboard.py:get_stats()`
- **Response**:
  ```json
  {"total_students": 120, "present_today": 45, "absent_today": 75, "sessions_today": 2}
  ```
- **Tables**: `students`, `attendance_records`, `sessions`
- **Note**: Counts from `attendance_records` (NFC system), NOT the manual `attendance` table.

---

### `GET /dashboard/doctor/stats?subject=<name>`
- **Auth**: JWT (Doctor)
- **Handler**: `dashboard.py:get_doctor_stats()`
- **Response**:
  ```json
  {"total_students": 50, "avg_attendance_rate": 78.5, "at_risk_students": 7}
  ```
- **Tables**: `attendance`, `attendance_records`, `sessions`
- **Note**: Primary source is `attendance` (manual weekly). Falls back to `attendance_records` if no manual data.
- **At-risk definition**: Students with 3+ consecutive absent weeks in any subject.

---

### `GET /dashboard/doctor/at-risk-list?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"success": true, "data": [{"student_id": 1, "name": "...", "level": "2", "streak": 4, "subject": "Math"}]}
  ```
- **Tables**: `attendance`, `students`

---

### `GET /dashboard/weekly?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"labels": ["الأسبوع 1", ...], "present": [10, 8, ...], "absent": [5, 7, ...]}
  ```
- **Tables**: `attendance`
- **Note**: Always returns 14 weeks (weeks without data get 0 values).

---

### `GET /dashboard/absent-today`
- **Auth**: JWT (Doctor)
- **Response**:
  ```json
  {"students": [...], "recent_subject": "Math", "subjects": ["Math", "Physics"]}
  ```
- **Tables**: `students`, `attendance_records`, `sessions`, `subjects`

---

### `POST /dashboard/notifications/send`
- **Auth**: JWT (Doctor/Admin)
- **Request**:
  ```json
  {"student_ids": [1, 2, 3], "subject": "Email subject", "body": "Email body [اسم الطالب]"}
  ```
- **Response**: `{"success": true, "message": "تم إرسال الإشعار لـ N طالب"}`
- **Tables**: `students`
- **Note**: Uses SMTP if configured. Falls back to simulation (console log) if not.

---

### `GET /dashboard/live-attendance`
- **Auth**: JWT (Doctor)
- **Response**: Array of last 50 scan records for doctor's sessions today.
- **Tables**: `attendance_records`, `students`, `sessions`

---

### `GET /dashboard/students?search=<term>`
- **Auth**: JWT (Doctor)
- **Response**: Full student list with attendance stats (total_sessions, attended_count, absences, attendance_pct, at_risk).
- **Tables**: `students`, `sessions`, `attendance_records`
- **⚠️ No pagination**: Returns all students.

---

### `POST /dashboard/students`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{name, email, password, nfc_uid}` (JSON or form-data)
- **Response**: `{"success": true, "id": <new_id>}`
- **Tables**: `students`

---

### `PUT /dashboard/students/<id>`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{name, email, nfc_uid}`
- **Tables**: `students`

---

### `DELETE /dashboard/students/<id>`
- **Auth**: JWT (Doctor/Admin)
- **Tables**: `students`, `attendance_records` (CASCADE DELETE in DB handles the rest)

---

### `GET /dashboard/ai-insights`
- **Auth**: JWT (Doctor)
- **Handler**: calls `generate_insights()` in `ai_engine.py`
- **Response**: `[{"student": "Name", "risk": 87, "level": "critical", "message": "..."}]`
- **Tables**: `students`, `sessions`, `attendance_records`
- **⚠️ N+1 correlated subqueries** per student.

---

### `GET /dashboard/schedule`
- **Auth**: JWT
- **Response**: Grouped by day: `{"السبت": [{subject, group, doctor, slot, start, end, hall, attendance_rate}]}`
- **Tables**: `schedule`, `users`, `attendance_records`, `students`
- **Note**: Returns `{}` silently if `schedule` table does not exist.

---

### `GET /dashboard/reports?from=&to=&subject=`
- **Auth**: JWT (Doctor)
- **Response**: `{summary: {total_sessions, total_students, present_pct, absent_pct}, students: [...], subjects: [...]}`
- **Tables**: `sessions`, `students`, `attendance_records`

---

### `GET /dashboard/current-session`
- **Auth**: JWT (Doctor)
- **Response**: `{session_id, subject, started_at, week_number, doctor_id}` or `{session_id: null}`
- **Tables**: `sessions`
- **⚠️ Side effect**: Auto-closes sessions open longer than 8 hours (mutates DB in GET request).

---

### `POST /dashboard/sessions/start`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject: "Math", week_number: 3}`
- **Response**: `{success: true, session_id: N}`
- **Tables**: `sessions`
- **Idempotent**: Returns existing session_id if one already active today.

---

### `POST /dashboard/sessions/end`
- **Auth**: JWT (Doctor/Admin)
- **Response**: `{success: true, subject: "Math", warnings: [...]}`
- **Tables**: `sessions`, `attendance`
- **Side effect**: Calls `check_consecutive_absence()` for each student in subject — may add warning objects to response.

---

### `GET /dashboard/grade-components?subject=<name>`
- **Auth**: JWT (Doctor)
- **Response**: `{"success": true, "components": [{id, component_name, max_score}]}`
- **Tables**: `grade_components`

---

### `POST /dashboard/grade-components`
- **Auth**: JWT (Doctor)
- **Request**: `{subject_name, component_name, max_score}`
- **Tables**: `grade_components`

---

### `DELETE /dashboard/grade-components/<id>`
- **Auth**: JWT (Doctor)
- **Tables**: `grade_components` (CASCADE deletes from `student_grades`)

---

### `GET /dashboard/grades?subject=<name>`
- **Auth**: JWT (Doctor/Admin)
- **Response**: `{students: [...], subjects: [...], current_subject: "Math", components: [...]}`
- **Tables**: `subjects`, `grade_components`, `students`, `student_grades`

---

### `POST /dashboard/grades`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{grades: [{student_id, component_id, score}]}`
- **Tables**: `student_grades` (INSERT ... ON DUPLICATE KEY UPDATE)

---

### `GET /dashboard/attendance?subject=<name>&week=<N>`
- **Auth**: JWT (Doctor)
- **Response**: Attendance data for a specific week.
- **Tables**: `attendance`, `students`

---

### `POST /dashboard/attendance`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject_name, week_number, student_id, status: "present|absent|cancelled", note}`
- **Tables**: `attendance` (INSERT ... ON DUPLICATE KEY UPDATE)

---

### `POST /dashboard/attendance/cancel`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{subject_name, week_number, note}`
- **Effect**: Sets ALL students to 'cancelled' for that subject/week.
- **Tables**: `attendance`, `students`

---

## DASHBOARD ENDPOINTS — STUDENT (`/dashboard/student/*`)

### `GET /dashboard/student/me`
- **Auth**: JWT (Student)
- **Response**:
  ```json
  {"user": {...}, "stats": {total_sessions, attended, attendance_rate}, "subjects": [{subject, total, attended}], "log": [...]}
  ```
- **Tables**: `students`, `sessions`, `attendance_records`, `subjects`

---

### `GET /dashboard/student/schedule`
- **Auth**: JWT (Student)
- **Response**: Same format as `/dashboard/schedule` (reuses doctor schedule endpoint)
- **Tables**: `schedule`, `users`

---

### `GET /dashboard/student/attendance?subject=<name>`
- **Auth**: JWT (Student)
- **Response**: `{"success": true, "records": {1: {"status": "present"}, 2: {...}, ...}}`
- **Tables**: `sessions`, `attendance_records`
- **⚠️ BUG**: Active definition (4th definition at line 1073) queries non-existent `user_id` column in `students`. Returns 500 for all requests.

---

### `GET /dashboard/student/grades`
- **Auth**: JWT (Student)
- **Response**: `{"grades": [{subject, doctor_name, components: [{name, score, max}], total, total_max}]}`
- **Tables**: `student_grades`, `grade_components`, `users`

---

### `POST /dashboard/student/me/photo`
- **Auth**: JWT (Student)
- **Request**: `multipart/form-data` with `photo` field
- **Response**: `{"success": true, "photo_url": "/static/uploads/..."}`
- **Tables**: `students`

---

## NFC ENDPOINTS

### `POST /nfc/scan`
- **Auth**: JWT (Doctor/Admin)
- **Request**: `{"nfc_uid": "ABCD1234", "session_id": 5}`
- **Response 200**: `{"success": true, "message": "تم تسجيل حضور Name", "student_name": "Name"}`
- **Response 409**: `{"success": false, "message": "مسجل مسبقاً", "duplicate": true}`
- **Tables**: `students`, `sessions`, `attendance_records`
- **Idempotency**: Guaranteed by `INSERT IGNORE` + DB `UNIQUE(student_id, session_id)`

---

## EXPORT ENDPOINTS (`/export/*`)

### `GET /export/attendance/<session_id>`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file download (`.xlsx`)
- **Tables**: `attendance_records`, `students`, `sessions`

### `GET /export/current`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file of current session (delegates to above)

### `GET /export/at-risk-word`
- **Auth**: JWT (Doctor/Admin)
- **Query**: `?subject=<name>` (optional)
- **Response**: Word document (`.docx`) of at-risk students

### `GET /export/weekly-attendance?subject=X&week=N`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file of single week attendance

### `GET /export/weekly-attendance/full?subject=X`
- **Auth**: JWT (Doctor/Admin)
- **Response**: Excel file — full 14-week attendance grid (students × weeks)

---

## SYSTEM ENDPOINTS

### `GET /`
- **Auth**: None
- **Response**: Serves `frontend/templates/index.html`

### `GET /health`
- **Auth**: None
- **Response**: `{"status": "ok"}`

### `GET /static/uploads/<filename>`
- **Auth**: None
- **Response**: Serves uploaded student/doctor photos
```

## docs/ARCHITECTURE.md
- **Description:** Source code and definitions for `docs/ARCHITECTURE.md`.

```markdown
# ARCHITECTURE.md
# Mushref-System-11 — System Architecture

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **Purpose**: Complete architectural reference for autonomous AI agents.

---

## 1. SYSTEM TOPOLOGY

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER                             │
│  Browser → index.html (served by Flask)                     │
│  ├── style.css          (77KB — all styles)                 │
│  ├── app.js             (145KB — all JS logic)              │
│  └── NFC Reader         (keyboard emulation → app.js)       │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP REST (JSON)
                      │ Authorization: Bearer <JWT>
┌─────────────────────▼───────────────────────────────────────┐
│                    API LAYER                                │
│  Flask (port 5000) — app.py                                 │
│  ├── /auth/*            (auth.py, password_reset.py)        │
│  ├── /dashboard/*       (dashboard.py — 2258 lines)         │
│  ├── /export/*          (export.py)                         │
│  └── /nfc/*             (nfc.py)                            │
└─────────────────────┬───────────────────────────────────────┘
                      │ mysql.connector (Raw SQL)
                      │ New TCP connection per request
┌─────────────────────▼───────────────────────────────────────┐
│                  DATABASE LAYER                             │
│  MySQL 8+ — mushref_db                                      │
│  ├── users              (doctors + admins)                  │
│  ├── students           (student accounts — separate table) │
│  ├── subjects           (courses per doctor)                │
│  ├── sessions           (lecture instances)                 │
│  ├── attendance_records (NFC auto-attendance log)           │
│  ├── attendance         (manual weekly attendance 1–14)     │
│  ├── grade_components   (dynamic grade schema per subject)  │
│  ├── student_grades     (actual student scores)             │
│  ├── schedule           (weekly lecture timetable)          │
│  └── password_resets    (OTP tokens — dual-table support)   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. REQUEST LIFECYCLE

```
1. User Action in Browser (click, form submit, NFC scan)
        ↓
2. app.js event handler fires
        ↓
3. apiFetch(path, options) called
   - Adds: Content-Type: application/json
   - Adds: Authorization: Bearer <TOKEN from localStorage>
        ↓
4. fetch() sends HTTP request to Flask (localhost:5000)
        ↓
5. Flask routes to matching Blueprint endpoint
        ↓
6. @jwt_required() decorator intercepts
   - Validates JWT signature and expiry
   - Populates get_jwt_identity() and get_jwt() claims
        ↓
7. Route handler executes:
   a. Reads request.get_json() or request.args
   b. Calls get_db() → new mysql.connector connection
   c. Opens cursor(dictionary=True)
   d. Executes parameterized SQL (%s placeholders)
   e. Fetches results
        ↓
8. try/finally ensures:
   cursor.close()
   db.close()
        ↓
9. return jsonify(result), status_code
        ↓
10. apiFetch() receives JSON response
    - Non-OK status → throws Error(data.message)
    - OK → returns data object
        ↓
11. Caller in app.js updates DOM via innerHTML or element.textContent
```

---

## 3. AUTHENTICATION LIFECYCLE

```
LOGIN FLOW:
  1. User fills form → selects role tab (doctor/student)
  2. app.js:doLogin() → POST /auth/login {email, password, role}
  3. auth.py:login():
     a. If role='doctor/admin' → query users table
     b. If role='student'      → query students table
     c. If role absent         → check users first, then students
     d. werkzeug.check_password_hash() compares
     e. JWT created: identity=str(user_id),
                     claims={role, name, account_type}
  4. Response: {success, token, role, name}
  5. app.js stores:
     - localStorage['mushref_token'] = token
     - localStorage['mushref_user']  = JSON.stringify({role, name})
  6. Dashboard rendered based on role

TOKEN USAGE:
  - Every subsequent request: Authorization: Bearer <token>
  - get_jwt_identity() → user/student ID (string)
  - get_jwt()['role'] → 'doctor' | 'admin' | 'student'
  - get_jwt()['account_type'] → 'user' | 'student'
  - Token expires after 24 hours

LOGOUT FLOW:
  1. app.js:doLogout()
  2. localStorage.removeItem('mushref_token')
  3. localStorage.removeItem('mushref_user')
  4. Show login page
  (No server-side token invalidation — JWT is stateless)
```

---

## 4. NFC ATTENDANCE LIFECYCLE

```
HARDWARE SETUP:
  NFC Reader is configured in keyboard-emulation mode.
  When a card is scanned, it types the UID as keystrokes
  then presses Enter (or sends a special terminator).

FRONTEND CAPTURE:
  1. document.addEventListener('keydown') buffers characters
  2. Characters accumulate in nfcBuffer string
  3. When Enter detected or buffer is long enough:
     → triggers submitNfcScan(nfcBuffer)
  4. nfcBuffer cleared, nfcTimer reset

API DISPATCH:
  5. POST /nfc/scan {nfc_uid: <buffer>, session_id: <currentSessionId>}
  6. nfc.py validates doctor/admin role
  7. Calls attendance.py:record_attendance(nfc_uid, session_id)

BACKEND LOGIC (record_attendance):
  Step 1: SELECT student by student_uid → students table
  Step 2: SELECT session by session_id → sessions table
  Step 3: Reject if session.status != 'active'
  Step 4: Check UNIQUE(student_id, session_id) → attendance_records
  Step 5: Check UNIQUE subject+week across all sessions (Phase 3 rule)
  Step 6: INSERT IGNORE INTO attendance_records (race-condition safe)
  Step 7: Check cursor.rowcount — if 0, it was a race-condition duplicate

RESPONSE:
  8. {success, message, student_name, student_photo}
  9. Frontend:
     - Success → green toast + success beep (880Hz → 1100Hz)
     - Duplicate → yellow toast + duplicate beep (400Hz × 2)
     - Error → red toast + error beep (300Hz sawtooth)
     - Live attendance feed updates via polling
```

---

## 5. DATABASE ARCHITECTURE

### Dual Attendance System Design
```
Two completely independent attendance tracking systems coexist:

System A — NFC Automatic:
  sessions → attendance_records
  (Event log. Immutable once written. NFC-driven.)
  Rule: One record per student per session.

System B — Manual Weekly:
  attendance (14-week table)
  (Editable state. Doctor-managed. Week 1–14.)
  Rule: One row per {student, subject, week, doctor}.
  Values: present | absent | cancelled

These systems are NOT synchronized automatically.
Both are queried independently for different dashboard sections.
```

### Schema Relationship Map
```
users ─────────────────────────┐
  │ (doctor_id FK)             │
  ▼                            ▼
subjects            grade_components
  │                      │
  │                      ▼ (component_id FK)
  │                 student_grades
  │                      │
  ▼                      │ (student_id FK)
sessions ──────────┐     │
  │ (session_id FK)│     ▼
  ▼                │   students ──────────────────┐
attendance_records ┘     │ (student_id FK)        │
                         ▼                        │
                      attendance               password_resets
                   (manual weekly)        (student_id or user_id)
```

---

## 6. EXPORT SYSTEM ARCHITECTURE

```
export.py generates files entirely in memory (BytesIO):

/export/attendance/<session_id>:
  → SQL JOIN: attendance_records + students + sessions
  → openpyxl: Build styled workbook
  → send_file(BytesIO, as_attachment=True)

/export/at-risk-word:
  → SQL: attendance table
  → Python: consecutive absence detection
  → python-docx: Build Word table
  → send_file(BytesIO, as_attachment=True)

/export/weekly-attendance?subject=X&week=N:
  → SQL: students LEFT JOIN attendance
  → openpyxl: Single week summary
  → send_file()

/export/weekly-attendance/full?subject=X:
  → SQL: All students + all 14 weeks of attendance
  → openpyxl: Grid (students × weeks)
  → send_file()

All exports:
  - Never touch disk (BytesIO stream)
  - Require doctor/admin role
  - File named: [Subject]_[Type]_[Date].xlsx/docx
```

---

## 7. AI ENGINE ARCHITECTURE

```
models/ai_engine.py — Deprivation Risk Predictor

AttendancePredictorNN:
  - Architecture: Single-layer Feed-Forward Perceptron
  - Activation: Sigmoid function
  - Weights: Hardcoded (not trained dynamically)
    w1 = 6.8 (absence impact)
    w2 = 2.4 (late impact)
    bias = -4.0

generate_insights(students):
  Input: List of {name, total_sessions, absences, lates}
  For each student:
    absence_ratio = absences / total_sessions
    late_ratio = lates / total_sessions
    z = (absence_ratio × 6.8) + (late_ratio × 2.4) - 4.0
    risk_pct = sigmoid(z) × 100
  
  Output thresholds:
    risk >= 85% → level: "critical"
    risk >= 60% → level: "warning"
    risk < 60%  → not included in output

  Sorted: highest risk first
  Called by: GET /dashboard/ai-insights
```

---

## 8. FRONTEND RENDERING ARCHITECTURE

```
Single Page Application — No framework.

Page Structure:
  index.html contains ALL pages as hidden divs.
  Only one div is visible at a time.

Navigation:
  showStudentPage(pageId) / showPage(pageId):
    → Remove 'active' class from all .page divs
    → Add 'active' class to target div

State Management:
  All state lives in:
    - localStorage (persistent across reload)
    - JS global variables (session only):
      TOKEN, CURRENT_USER, currentRole,
      currentSessionId, lineChartInst, donutChartInst,
      nfcBuffer, nfcTimer, nfcReadingEnabled,
      sessionTimerInterval, sessionStartTime

DOM Update Strategy:
  - Imperative: element.innerHTML = generated_html_string
  - No Virtual DOM
  - No reactive bindings
  - Charts via Chart.js on <canvas> elements

Bilingual System:
  t(ar, en) → returns Arabic or English string
  based on localStorage['mushref_lang']
  Language switch triggers manual re-render.
```
```

## docs/DATABASE_INTELLIGENCE.md
- **Description:** Source code and definitions for `docs/DATABASE_INTELLIGENCE.md`.

```markdown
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
```

## docs/DEPENDENCY_GRAPH.md
- **Description:** Source code and definitions for `docs/DEPENDENCY_GRAPH.md`.

```markdown
# DEPENDENCY_GRAPH.md
# Mushref-System-11 — Complete Dependency Graph

> **Generated**: 2026-04-28 | **AI Agent Phase**: 1 of 4
> **Purpose**: Exhaustive inter-file dependency map for safe modification planning.

---

## 1. IMPORT DEPENDENCY TREE

```
app.py
  ├── IMPORTS: config.py            [get_config()]
  ├── IMPORTS: routes/auth.py       [auth_bp]
  ├── IMPORTS: routes/dashboard.py  [dashboard_bp]
  ├── IMPORTS: routes/export.py     [export_bp]
  ├── IMPORTS: routes/nfc.py        [nfc_bp]
  └── IMPORTS: routes/password_reset.py [password_reset_bp]

routes/auth.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: flask_jwt_extended   [create_access_token]

routes/dashboard.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: models/ai_engine.py  [generate_insights()]
  └── IMPORTS: config.py            [Config.EMAIL_*] (inline, at call time)

routes/export.py
  └── IMPORTS: models/attendance.py [get_db()]

routes/nfc.py
  └── IMPORTS: models/attendance.py [record_attendance()]

routes/password_reset.py
  ├── IMPORTS: models/attendance.py [get_db()]
  └── IMPORTS: config.py            [Config.*] (inline, at call time)

models/attendance.py
  └── IMPORTS: mysql.connector      [raw TCP connection]

models/ai_engine.py
  └── IMPORTS: math                 [math.exp() for sigmoid]

config.py
  └── IMPORTS: os                   [os.environ.get()]
```

---

## 2. ROUTE-TO-MODEL DEPENDENCY MAP

| Route File | Models Called | DB Tables Accessed |
|---|---|---|
| `auth.py` | `get_db()` | `users`, `students` |
| `dashboard.py` | `get_db()`, `generate_insights()` | `users`, `students`, `subjects`, `sessions`, `attendance_records`, `attendance`, `grade_components`, `student_grades`, `schedule` |
| `export.py` | `get_db()` | `students`, `sessions`, `attendance_records`, `attendance`, `grade_components`, `student_grades` |
| `nfc.py` | `record_attendance()` | `students`, `sessions`, `attendance_records` |
| `password_reset.py` | `get_db()` | `users`, `students`, `password_resets` |

---

## 3. FRONTEND → BACKEND CALL MAP

```
app.js:apiFetch()
  ├── POST  /auth/login               → routes/auth.py:login()
  ├── POST  /auth/forgot-password     → routes/password_reset.py:forgot_password()
  ├── POST  /auth/verify-otp          → routes/password_reset.py:verify_otp()
  ├── POST  /auth/reset-password      → routes/password_reset.py:reset_password()
  │
  ├── GET   /dashboard/me             → routes/dashboard.py:get_me()
  ├── GET   /dashboard/stats          → routes/dashboard.py:get_stats()
  ├── GET   /dashboard/doctor/stats   → routes/dashboard.py:get_doctor_stats()
  ├── GET   /dashboard/doctor/at-risk-list → routes/dashboard.py:get_at_risk_list()
  ├── GET   /dashboard/weekly         → routes/dashboard.py:get_weekly()
  ├── GET   /dashboard/absent-today   → routes/dashboard.py:get_absent_today()
  ├── POST  /dashboard/notifications/send → routes/dashboard.py:send_notifications()
  ├── GET   /dashboard/live-attendance → routes/dashboard.py:get_live_attendance()
  ├── GET   /dashboard/students        → routes/dashboard.py:get_students()
  ├── GET   /dashboard/students/summary → routes/dashboard.py:get_students_summary()
  ├── POST  /dashboard/students        → routes/dashboard.py:add_student()
  ├── PUT   /dashboard/students/<id>   → routes/dashboard.py:edit_student()
  ├── DELETE /dashboard/students/<id>  → routes/dashboard.py:delete_student_api()
  ├── GET   /dashboard/ai-insights     → routes/dashboard.py:get_ai_insights()
  ├── GET   /dashboard/schedule        → routes/dashboard.py:get_schedule()
  ├── GET   /dashboard/reports         → routes/dashboard.py:get_reports()
  ├── GET   /dashboard/current-session → routes/dashboard.py:get_current_session()
  ├── POST  /dashboard/sessions/start  → routes/dashboard.py:start_session()
  ├── POST  /dashboard/sessions/end    → routes/dashboard.py:end_session()
  ├── GET   /dashboard/grade-components → routes/dashboard.py:get_grade_components()
  ├── POST  /dashboard/grade-components → routes/dashboard.py:add_grade_component()
  ├── DELETE /dashboard/grade-components/<id> → routes/dashboard.py:delete_grade_component()
  ├── GET   /dashboard/grades          → routes/dashboard.py:get_grades()
  ├── POST  /dashboard/grades          → routes/dashboard.py:save_grades_batch()
  ├── GET   /dashboard/attendance      → routes/dashboard.py:get_attendance_week()
  ├── POST  /dashboard/attendance      → routes/dashboard.py:save_attendance()
  ├── POST  /dashboard/attendance/cancel → routes/dashboard.py:cancel_week()
  ├── GET   /dashboard/me (PUT)        → routes/dashboard.py:update_me()
  │
  ├── GET   /dashboard/student/me      → routes/dashboard.py:get_my_data()
  ├── GET   /dashboard/student/schedule → routes/dashboard.py:get_student_schedule()
  ├── GET   /dashboard/student/attendance → routes/dashboard.py:get_student_attendance()
  ├── GET   /dashboard/student/grades  → routes/dashboard.py:get_student_grades()
  ├── POST  /dashboard/student/me/photo → routes/dashboard.py:upload_student_photo()
  │
  ├── POST  /nfc/scan                  → routes/nfc.py:scan()
  │
  ├── GET   /export/attendance/<id>    → routes/export.py:export_attendance()
  ├── GET   /export/current            → routes/export.py:export_current_session()
  ├── GET   /export/at-risk-word       → routes/export.py:export_at_risk_word()
  ├── GET   /export/weekly-attendance  → routes/export.py:export_weekly_attendance()
  └── GET   /export/weekly-attendance/full → routes/export.py:export_full_attendance()
```

---

## 4. DATABASE TABLE DEPENDENCY MAP

```
users
  ├── REFERENCED BY: sessions.doctor_id (FK)
  ├── REFERENCED BY: subjects.doctor_id (FK)
  ├── REFERENCED BY: schedule.doctor_id (FK, nullable)
  ├── REFERENCED BY: attendance.doctor_id (FK)
  ├── REFERENCED BY: grade_components.doctor_id (FK)
  └── REFERENCED BY: password_resets.user_id (FK, nullable)

students
  ├── REFERENCED BY: attendance_records.student_id (FK, CASCADE DELETE)
  ├── REFERENCED BY: attendance.student_id (FK, CASCADE DELETE)
  ├── REFERENCED BY: student_grades.student_id (FK, CASCADE DELETE)
  └── REFERENCED BY: password_resets.student_id (FK, nullable, CASCADE DELETE)

sessions
  ├── DEPENDS ON: users (doctor_id FK)
  └── REFERENCED BY: attendance_records.session_id (FK, CASCADE DELETE)

grade_components
  ├── DEPENDS ON: users (doctor_id FK)
  └── REFERENCED BY: student_grades.component_id (FK, CASCADE DELETE)

attendance        [manual weekly — doctor-managed]
  ├── DEPENDS ON: students (student_id FK)
  └── DEPENDS ON: users (doctor_id FK)

attendance_records [automatic NFC — event log]
  ├── DEPENDS ON: students (student_id FK)
  └── DEPENDS ON: sessions (session_id FK)
```

---

## 5. CONFIG PROPAGATION MAP

```
config.py:Config class
  ├── DB credentials  → attendance.py:get_db() [reads os.environ directly, NOT from Config]
  │   ⚠️ Config class DB values are NOT used by routes — only by migration scripts
  │   ⚠️ Routes read os.environ directly via get_db()
  │
  ├── JWT settings    → app.py:JWTManager(app)
  │
  ├── EMAIL_*         → dashboard.py:send_notifications() [inline import of Config]
  │                  → password_reset.py:send_otp_email() [inline import of Config]
  │
  └── TWILIO_*        → password_reset.py:send_otp_sms/whatsapp() [inline import of Config]
```

> ⚠️ **Critical Config Duality**: `attendance.py:get_db()` reads DB credentials directly
> from `os.environ` (not from `Config` class). This means `Config.MYSQL_*` values
> are only used by migration scripts. Routes always use environment variables.

---

## 6. RISK PROPAGATION: "What breaks if X changes?"

| If You Change | What Breaks |
|---|---|
| `attendance.py:get_db()` signature | ALL routes fail (100% breakage) |
| `attendance.py:record_attendance()` | NFC scan system fails |
| `auth.py:login()` JWT claims structure | `dashboard.py:get_jwt()` claim reads fail |
| Any `dashboard.py` route URL | `app.js:apiFetch()` calls 404 |
| Any `index.html` DOM element ID | `app.js` querySelector fails silently |
| `apiFetch()` signature in `app.js` | All API calls in `app.js` fail |
| `localStorage` key names | Session state lost on page reload |
| `schema.sql` table column names | ALL raw SQL queries fail with column not found |
| `attendance` table UNIQUE constraint | NFC idempotency protection destroyed |
| `attendance_records` UNIQUE constraint | Double-scan protection destroyed |
| `sessions.status` ENUM values | Session lifecycle logic breaks |

---

## 7. EXTERNAL DEPENDENCY INVENTORY

| Dependency | Source | Required? | Failure Mode |
|---|---|---|---|
| MySQL server | Local/Remote | ✅ REQUIRED | All API calls fail with 500 |
| SMTP server | Config optional | ❌ Optional | Simulation mode (logs only) |
| Twilio API | Config optional | ❌ Optional | Simulation mode (logs only) |
| Chart.js | CDN | Frontend | Charts don't render |
| Font Awesome | CDN | Frontend | Icons become text |
| Google Fonts | CDN | Frontend | Font fallback to system |

---

## 8. PYTHON PACKAGE DEPENDENCIES

```
requirements.txt critical packages:
  flask>=2.x                  → Web framework
  flask-jwt-extended>=4.x     → JWT token management
  flask-cors>=3.x             → CORS middleware
  mysql-connector-python>=8.x → Raw SQL connection
  werkzeug>=2.x               → Password hashing + file security
  openpyxl>=3.x               → Excel export
  python-docx>=0.x            → Word document export
  twilio                      → OTP SMS/WhatsApp (optional)
```
```

## docs/DEVELOPER_WARNINGS.md
- **Description:** Source code and definitions for `docs/DEVELOPER_WARNINGS.md`.

```markdown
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
```

## docs/FAILURE_MODES.md
- **Description:** Source code and definitions for `docs/FAILURE_MODES.md`.

```markdown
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
```

## docs/FILE_MAP.md
- **Description:** Source code and definitions for `docs/FILE_MAP.md`.

```markdown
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
```

## docs/FRONTEND_FLOW.md
- **Description:** Source code and definitions for `docs/FRONTEND_FLOW.md`.

```markdown
# FRONTEND_FLOW.md
# Mushref-System-11 — Frontend Flow Reference

> **Generated**: 2026-04-28 | **AI Agent Phase**: 2 of 4
> **File**: `frontend/static/app.js` (3408 lines) + `frontend/templates/index.html` (78KB)

---

## 1. INITIALIZATION SEQUENCE

```
Browser loads index.html
  → <link> loads style.css
  → <script src="/static/app.js"> loads and immediately executes:
    1. Read localStorage['mushref_lang']   → set getLang()
    2. Read localStorage['mushref_token']  → set TOKEN global
    3. Parse localStorage['mushref_user']  → set CURRENT_USER global
    4. Set currentRole = 'doctor' (default)
    5. Initialize NFC globals (nfcBuffer='', nfcTimer=null, nfcReadingEnabled=false)
    6. Initialize Chart instances (donutChartInst=null, lineChartInst=null)
    7. Attach document.addEventListener('keydown') for NFC capture
    8. Attach document.addEventListener('click') for dropdown close
  → DOMContentLoaded fires:
    → initTheme() — apply dark/light from localStorage['mushref_theme']
    → Check if TOKEN exists:
       - YES: call apiFetch('/dashboard/me') to verify token → render dashboard
       - NO:  show login page
```

---

## 2. GLOBAL STATE VARIABLES

| Variable | Type | Source | Purpose |
|---|---|---|---|
| `TOKEN` | String\|null | `localStorage['mushref_token']` | JWT for API auth |
| `CURRENT_USER` | Object\|null | `localStorage['mushref_user']` (JSON) | Cached user data |
| `currentRole` | String | Set on login | `'doctor'` or `'student'` |
| `currentSessionId` | Number\|null | API response | Active NFC session |
| `nfcBuffer` | String | Keyboard events | Accumulates NFC keystrokes |
| `nfcTimer` | Interval\|null | setTimeout | Resets buffer after silence |
| `nfcReadingEnabled` | Boolean | Session start/end | Gates NFC input |
| `sessionTimerInterval` | Interval\|null | setInterval | Session duration display |
| `sessionStartTime` | Date\|null | API response | Session start timestamp |
| `donutChartInst` | Chart\|null | Chart.js | Doctor stats donut chart |
| `lineChartInst` | Chart\|null | Chart.js | Weekly attendance line chart |
| `subjectTimeInterval` | Interval\|null | setInterval | Student subject view timer |
| `audioCtx` | AudioContext\|null | Web Audio API | NFC feedback sounds |

---

## 3. LOCALSTORAGE KEY REGISTRY (MUST NOT CHANGE)

| Key | Value Type | Purpose |
|---|---|---|
| `mushref_token` | JWT string | Authentication token |
| `mushref_user` | JSON string | `{role, name}` user cache |
| `mushref_lang` | `'ar'` \| `'en'` | UI language preference |
| `mushref_theme` | `'dark'` \| `'light'` | Visual theme preference |
| `viewed_<subjectName>` | JSON array | Material "viewed" state per subject |

---

## 4. `apiFetch()` — CORE API WRAPPER

```javascript
async function apiFetch(path, options = {}) {
  // 1. Build headers
  headers['Content-Type'] = 'application/json'  (unless FormData)
  if (TOKEN) headers['Authorization'] = `Bearer ${TOKEN}`
  
  // 2. Send fetch request to API + path
  const res = await fetch(API + path, {...options, headers})
  
  // 3. Verify JSON response (non-JSON → throws)
  // 4. Parse JSON
  // 5. If !res.ok → throw Error(data.message || `HTTP ${res.status}`)
  // 6. Return data
}
```

**Critical rule**: `API` constant is `''` (empty string), making all paths relative to the same origin. This means Flask serves both the HTML and the API on port 5000.

---

## 5. LOGIN FLOW

```
1. User selects role tab (Doctor/Student)
   → currentRole = 'doctor' or 'student'

2. User submits login form
   → doLogin() called
   → POST /auth/login {email, password, role: currentRole}

3. On success:
   → TOKEN = response.token
   → localStorage['mushref_token'] = TOKEN
   → localStorage['mushref_user'] = JSON.stringify({role, name})
   → CURRENT_USER = {role, name}
   → showDashboard(role):
      IF 'doctor' or 'admin' → showDoctorDashboard()
      IF 'student' → showStudentDashboard()

4. showDoctorDashboard():
   → hide login page
   → show .doctor-dashboard div
   → loadDoctorData() → parallel API calls for stats, weekly, me, etc.

5. showStudentDashboard():
   → hide login page
   → show .student-dashboard div
   → loadStudentData() → apiFetch('/dashboard/student/me')
```

---

## 6. NAVIGATION SYSTEM

### Doctor Navigation
```
Doctor sidebar nav items → showPage(pageId, el):
  1. Remove 'active' from all .page divs
  2. Add 'active' to #page-<pageId>
  3. Update page title
  4. Load page-specific data:
     'overview'      → loadDashboardOverview()
     'attendance'    → loadAttendancePage()
     'grades'        → loadGradesPage()
     'reports'       → loadReportsPage()
     'notifications' → loadNotificationsPage()
     'schedule'      → loadSchedule()
```

### Student Navigation
```
Student sidebar nav items → showStudentPage(pageId, el):
  1. Remove 'active' from all .student-page divs
  2. Add 'active' to #page-<pageId>
  3. Update student-page-title element
  4. Page-specific load:
     's-academic' → loadAcademicDashboard()
```

---

## 7. NFC KEYBOARD BUFFER SYSTEM

```javascript
document.addEventListener('keydown', function(e) {
  if (!nfcReadingEnabled) return;        // Gate check
  
  if (e.key === 'Enter') {
    // NFC scan complete
    if (nfcBuffer.length >= MINIMUM_UID_LENGTH) {
      submitNfcScan(nfcBuffer);          // Fire API call
    }
    nfcBuffer = '';
    clearTimeout(nfcTimer);
    return;
  }
  
  // Printable character — accumulate
  if (e.key.length === 1) {
    nfcBuffer += e.key;
    clearTimeout(nfcTimer);
    nfcTimer = setTimeout(() => { nfcBuffer = ''; }, 100); // Reset after 100ms silence
  }
});

function submitNfcScan(uid) {
  POST /nfc/scan {nfc_uid: uid, session_id: currentSessionId}
  → Success: playSuccess() + green toast
  → Duplicate: playDuplicate() + yellow toast
  → Error: playError() + red toast
  → Refresh live attendance feed
}
```

**Critical**: `nfcReadingEnabled` is a gate. NFC only works when a session is active.

---

## 8. DOM UPDATE STRATEGY

The frontend uses **imperative string interpolation** exclusively:

```javascript
// Pattern used everywhere:
element.innerHTML = data.map(item => `
  <div class="card" id="item-${item.id}">
    <span>${item.name}</span>
  </div>
`).join('');
```

**Consequences**:
- Every innerHTML update destroys existing event listeners on child elements.
- Event handlers must be added via `onclick="functionName()"` inline attributes or re-attached after render.
- No Virtual DOM diffing — entire sections are rewritten on every data refresh.

---

## 9. CHART RENDERING SYSTEM

```javascript
// Charts are rendered on <canvas> elements in index.html
// Chart.js instances stored in globals to allow destroy+recreate

function renderWeeklyChart(labels, present, absent) {
  if (lineChartInst) lineChartInst.destroy();  // Prevent duplicate canvases
  const ctx = document.getElementById('weeklyChart').getContext('2d');
  lineChartInst = new Chart(ctx, { type: 'line', data: {...}, options: {...} });
}

// ⚠️ Canvas element MUST exist in DOM before Chart.js is called.
// If the page div is hidden (.active not applied), canvas may have 0 dimensions.
// Always initialize charts AFTER the page is shown.
```

---

## 10. BILINGUAL TRANSLATION SYSTEM

```javascript
function getLang() {
  return localStorage.getItem('mushref_lang') || 'ar';
}

function t(ar, en) {
  return getLang() === 'ar' ? ar : en;
}

// Usage:
element.textContent = t('حاضر', 'Present');

// Language switch:
function setLanguage(lang) {
  localStorage.setItem('mushref_lang', lang);
  // Full page re-render required — no reactive binding
  location.reload();  // OR manual re-call of all render functions
}
```

**Limitation**: Language is checked at call time. Switching language after initial render requires re-calling all render functions or reloading the page.

---

## 11. THEME SYSTEM

```javascript
function initTheme() {
  const saved = localStorage.getItem('mushref_theme') || 'dark';
  document.body.classList.toggle('light-theme', saved === 'light');
}

function toggleTheme() {
  const isLight = document.body.classList.toggle('light-theme');
  localStorage.setItem('mushref_theme', isLight ? 'light' : 'dark');
}
```

CSS Variables in `style.css` respond to `.light-theme` class on `<body>`. All colors defined as CSS custom properties (`:root` and `.light-theme` overrides).

---

## 12. AUDIO FEEDBACK SYSTEM

```javascript
// Web Audio API — no audio files needed
function playSuccess()   { playBeep(880, 0.15); setTimeout(() => playBeep(1100, 0.2), 150); }
function playError()     { playBeep(300, 0.3, 'sawtooth'); }
function playDuplicate() { playBeep(400, 0.15); setTimeout(() => playBeep(400, 0.15), 200); }

// AudioContext is lazily created on first beep (browser autoplay policy)
```

---

## 13. SETTINGS DROPDOWNS

Two independent dropdown menus:
- `#doctor-settings-dropdown` — toggled by `#doctor-settings-gear` button
- `#student-settings-dropdown` — toggled by `#student-settings-gear` button

Both closed by the global `document.addEventListener('click')` handler when clicking outside.
```

## docs/PROJECT_ANALYSIS.md
- **Description:** Source code and definitions for `docs/PROJECT_ANALYSIS.md`.

```markdown
# PROJECT_ANALYSIS.md
# Mushref-System-11 — Complete Project Analysis

> **Generated**: 2026-04-28 | **AI Agent Phase**: 1 of 4
> **Purpose**: AI-readable project audit for autonomous developer orientation.

---

## 1. SYSTEM OVERVIEW

| Property | Value |
|---|---|
| System Name | Mushref-System-11 |
| Architecture Pattern | Monolithic SPA + REST API |
| Backend Runtime | Python 3.x / Flask |
| Frontend Runtime | Vanilla JavaScript (No framework) |
| Database | MySQL 8+ via raw `mysql.connector` |
| Authentication | JWT (Flask-JWT-Extended, 24h TTL) |
| Password Hashing | Werkzeug PBKDF2/SHA-256 |
| Hardware Input | NFC Reader (keyboard-emulation mode) |
| Deployment Model | Single-process Flask dev server (`python app.py`) |
| Current Port | 5000 |
| Entry Point | `backend/app.py` |

---

## 2. CODEBASE TOPOLOGY

```
mushref-system11-master/
├── backend/                        # ⚙️ Flask API Server
│   ├── app.py                      # 🔴 CRITICAL: Entry point + blueprint aggregator
│   ├── config.py                   # 🔴 CRITICAL: JWT, DB, SMTP, Twilio config
│   ├── requirements.txt            # Package dependencies
│   ├── reset_passwords.py          # Admin utility (standalone script)
│   ├── models/
│   │   ├── attendance.py           # 🔴 CRITICAL: get_db() factory + NFC record logic
│   │   └── ai_engine.py            # AI Perceptron for deprivation risk
│   ├── routes/
│   │   ├── auth.py                 # 🔴 CRITICAL: Login endpoint (dual-table)
│   │   ├── dashboard.py            # 🔴 GOD OBJECT: 2258 lines, all API routes
│   │   ├── export.py               # Excel/Word export endpoints
│   │   ├── nfc.py                  # Thin NFC scan wrapper
│   │   └── password_reset.py       # OTP forgot-password flow
│   ├── database/
│   │   ├── schema.sql              # 🔴 CRITICAL: Full DB schema (DESTRUCTIVE)
│   │   ├── migrate.py              # Initial DB setup runner
│   │   ├── migrate_db.py           # Full DB recreate runner
│   │   ├── migrate_attendance.py   # Attendance table migration
│   │   └── migrate_grades.py       # Grades table migration
│   ├── seeds/                      # Seed data scripts
│   │   ├── seed_doctors.py
│   │   ├── seed_students.py
│   │   └── seed_subjects.py
│   └── scripts/                    # Admin operational scripts
│
├── frontend/
│   ├── templates/
│   │   └── index.html              # 🔴 GOD FILE: All HTML fragments (78KB)
│   └── static/
│       ├── app.js                  # 🔴 GOD OBJECT: 3408 lines, all JS logic
│       ├── style.css               # 77KB: All styles
│       ├── default_avatar.png/.svg # UI assets
│       └── uploads/                # Runtime student photo storage
│
├── tools/
│   └── build_exe.bat               # EXE packaging tool
├── .env.example                    # Environment variable template
├── DEVELOPMENT.md                  # Human developer guide
└── VERSION.json                    # Version tracking
```

---

## 3. IDENTIFIED GOD OBJECTS

### 3.1 `backend/routes/dashboard.py` — 2258 Lines
The most critical technical debt in the system. It handles:
- Doctor stats and KPIs
- Student CRUD operations
- Weekly attendance data queries
- AI insights routing
- Schedule management
- Session start/end lifecycle
- Grade components CRUD
- Student grade management
- Manual attendance (14-week) saving
- Consecutive absence detection
- Notification sending
- Student self-service endpoints
- Profile photo uploads

**Impact**: Any regression here breaks the majority of the application.

### 3.2 `frontend/static/app.js` — 3408 Lines
Handles ALL frontend logic in a single file:
- Theme management
- Translation/localization (`t(ar, en)`)
- NFC keyboard buffer and scan dispatch
- `apiFetch()` API wrapper
- Login/logout flow
- Doctor dashboard rendering
- Student dashboard rendering
- Subject detail pages
- Charts (Chart.js)
- Grade management
- Attendance grid rendering
- Notifications UI
- Reports rendering
- PDF/Excel export triggers
- Session timer

---

## 4. HIDDEN COUPLINGS DETECTED

| Coupling | Files Involved | Risk |
|---|---|---|
| DOM IDs hardcoded in JS | `app.js` ↔ `index.html` | 🔴 EXTREME — Any ID rename in HTML breaks JS silently |
| `localStorage` keys hardcoded | `app.js` only | 🟠 HIGH — Keys: `mushref_token`, `mushref_user`, `mushref_lang`, `mushref_theme` |
| `check_consecutive_absence()` called inside `end_session()` | `dashboard.py` internal | 🟡 MED — Side-effect on session end |
| `export.py` duplicates at-risk detection logic | `dashboard.py` vs `export.py` | 🟡 MED — Logic divergence risk |
| `get_db()` creates new TCP connection per call | All routes | 🔴 HIGH — No connection pooling |
| `dashboard.py` line 1003-1125 — `get_student_attendance()` is defined 4 TIMES | `dashboard.py` | 🔴 BUG — Only the last definition is active in Flask |
| Schedule endpoint silently returns `{}` on table-not-found | `dashboard.py:get_schedule()` | 🟡 MED — Swallowed exception |
| Session auto-close after 8h triggered inside GET request | `dashboard.py:get_current_session()` | 🟡 MED — Side effect in a read endpoint |
| `Config.EMAIL_*` referenced directly inside a route | `dashboard.py:send_notifications()` | 🟠 HIGH — Config coupling inside business logic |

---

## 5. DUPLICATE LOGIC IDENTIFIED

| Logic | Locations | Notes |
|---|---|---|
| At-risk student detection (consecutive absences) | `dashboard.py:get_at_risk_list()`, `dashboard.py:check_consecutive_absence()`, `export.py:export_at_risk_word()` | Identical algorithm, three implementations |
| `find_account_by_email()` dual-table lookup | `auth.py` (inline), `password_reset.py` (extracted to helper) | Partially extracted — auth.py still has inline version |
| `get_db()` try/finally cursor teardown pattern | Every route in every route file | Repeated boilerplate ~40+ times |
| OTP delivery simulation fallback | `password_reset.py` × 3 providers | Same simulation pattern repeated |

---

## 6. SCALABILITY BOTTLENECKS

| Issue | Location | Risk |
|---|---|---|
| No DB connection pooling | `attendance.py:get_db()` | 🔴 New TCP connection per HTTP request |
| No pagination on student list | `dashboard.py:get_students()` | 🟠 Full table scan; fails at scale |
| No pagination on reports | `dashboard.py:get_reports()` | 🟠 Hardcoded `LIMIT 50` only |
| `get_ai_insights()` runs N+1 correlated subqueries | `dashboard.py:get_ai_insights()` | 🟠 O(students) correlated subqueries |
| `get_students_summary()` runs 5 sequential queries | `dashboard.py` | 🟡 Could be a single query |
| Live attendance via polling (no WebSockets) | `app.js` + `/dashboard/live-attendance` | 🟡 Polling overhead |

---

## 7. SECURITY OBSERVATIONS

| Observation | Severity |
|---|---|
| Default `SECRET_KEY` and `JWT_SECRET_KEY` hardcoded in config.py | 🔴 Must be overridden via `.env` in production |
| `CORS_ORIGINS = "*"` — Allows all origins | 🟠 Accept in dev; restrict in production |
| No input length validation on student name/email fields | 🟡 Injection risk mitigated by parameterized SQL |
| Password min-length is 3 characters | 🟡 `password_reset.py` line 554 — Very weak policy |
| OTP is hashed with SHA-256 (not bcrypt) | 🟡 Acceptable for short-lived 6-digit codes |
| Rate limit: 3 OTP requests per 15 minutes per account | ✅ Adequate |
| `INSERT IGNORE` + DB `UNIQUE KEY` protect attendance idempotency | ✅ Robust |

---

## 8. CRITICAL BUG: DUPLICATE FUNCTION DEFINITIONS

**Location**: `dashboard.py` lines 967–1125

The route handler `get_student_attendance()` is **defined 4 times** in sequence. In Python/Flask, only the **last definition** (lines 1073–1125) is active. The earlier definitions (lines 967–1037) are dead code that can never be reached. Three of the four versions are safe; the last version has a logic error — it queries `users` table for the student, then tries `SELECT id FROM students WHERE user_id=%s` which does not exist in the current schema (students table has no `user_id` FK).

**Impact**: The `/dashboard/student/attendance` endpoint will return 500 for all students.

> ⚠️ This must be flagged for the developer. This is a **production bug**.

---

## 9. FRAMEWORK & LIBRARY INVENTORY

| Library | Version Constraint | Purpose |
|---|---|---|
| Flask | Core | Web framework |
| flask-jwt-extended | Core | JWT auth |
| flask-cors | Core | CORS middleware |
| mysql-connector-python | Core | Raw SQL DB access |
| werkzeug | Core | Password hashing, file utils |
| openpyxl | Core | Excel file generation |
| python-docx | Core | Word document generation |
| twilio | Optional | SMS/WhatsApp OTP |
| Chart.js | Frontend CDN | Chart rendering |
| Font Awesome | Frontend CDN | Icon library |

---

## 10. SUMMARY SCORECARD

| Category | Score | Notes |
|---|---|---|
| Security | 6/10 | Good parameterized SQL; weak CORS/secrets in defaults |
| Maintainability | 3/10 | God objects, no tests, duplicated logic |
| Scalability | 3/10 | No pooling, no pagination, polling |
| Documentation | 4/10 | Good inline comments; no API spec |
| Test Coverage | 0/10 | No test suite detected |
| Architecture Clarity | 4/10 | Clear intent; poor execution separation |
| Data Integrity | 8/10 | Robust DB constraints, idempotent attendance |
```

## docs/QUICK_CONTEXT.md
- **Description:** Source code and definitions for `docs/QUICK_CONTEXT.md`.

```markdown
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
```

## docs/README.md
- **Description:** Source code and definitions for `docs/README.md`.

```markdown
# Mushref-System-11 — AI Documentation Suite

> **Version**: 1.0.0 | **Generated**: 2026-04-28
> **Purpose**: AI-readable, autonomous-developer-ready architecture memory.
> **Coverage**: Complete. All 4 phases executed.

---

## 📚 DOCUMENTATION INDEX

### 🚀 START HERE
| File | Purpose | Read When |
|---|---|---|
| **[QUICK_CONTEXT.md](QUICK_CONTEXT.md)** | Ultra-dense system summary | First time on project |
| **[SYSTEM_INVARIANTS.md](SYSTEM_INVARIANTS.md)** | Rules that must never be broken | Before ANY modification |
| **[AI_SAFE_RULES.md](AI_SAFE_RULES.md)** | Safe modification patterns and anti-patterns | Before writing code |

---

### 🔍 ANALYSIS (Phase 1)
| File | Purpose |
|---|---|
| **[PROJECT_ANALYSIS.md](PROJECT_ANALYSIS.md)** | Full system audit: god objects, bugs, couplings, bottlenecks |
| **[DEPENDENCY_GRAPH.md](DEPENDENCY_GRAPH.md)** | Complete import tree, route→model map, risk propagation |
| **[RISK_ANALYSIS.md](RISK_ANALYSIS.md)** | Per-file risk levels, modification matrix, invariants |

---

### 📖 REFERENCE (Phase 2)
| File | Purpose |
|---|---|
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | System topology, request lifecycle, auth/NFC/session flow |
| **[FILE_MAP.md](FILE_MAP.md)** | Every file: purpose, callers, dependencies, risk |
| **[API_REFERENCE.md](API_REFERENCE.md)** | Every endpoint: method, auth, request, response, DB tables |
| **[DATABASE_INTELLIGENCE.md](DATABASE_INTELLIGENCE.md)** | Full schema, constraints, cascades, query patterns |
| **[FRONTEND_FLOW.md](FRONTEND_FLOW.md)** | SPA lifecycle, state, navigation, NFC, charts, i18n |
| **[AI_SYSTEM.md](AI_SYSTEM.md)** | Perceptron math, inputs, thresholds, weaknesses |
| **[DEVELOPER_WARNINGS.md](DEVELOPER_WARNINGS.md)** | 20 categorized warnings with code examples |
| **[FAILURE_MODES.md](FAILURE_MODES.md)** | 15 failure scenarios with triggers and recovery |
| **[RUNTIME_CONTRACTS.md](RUNTIME_CONTRACTS.md)** | Behavioral contracts for every major component |

---

### 🛠️ PLANNING (Phase 4)
| File | Purpose |
|---|---|
| **[REFACTOR_ROADMAP.md](REFACTOR_ROADMAP.md)** | Phased improvement plan with concrete code |

---

## ⚠️ CRITICAL KNOWN BUG

> **BUG-001 (PRODUCTION)**: `GET /dashboard/student/attendance` returns **HTTP 500** for all students.
> **Cause**: `get_student_attendance()` defined 4 times in `dashboard.py` (lines 967–1125). The active last definition queries a non-existent `students.user_id` column.
> **Fix**: See `REFACTOR_ROADMAP.md → P1.1`.

---

## 🔒 TOP 10 INVARIANTS (NEVER BREAK)

1. `INSERT IGNORE` in `record_attendance()` — NFC idempotency
2. `UNIQUE(student_id, session_id)` on `attendance_records`
3. `UNIQUE(student_id, subject_name, week_number, doctor_id)` on `attendance`
4. JWT claims structure: `{role, name, account_type}`
5. `localStorage` keys: `mushref_token`, `mushref_user`, `mushref_lang`, `mushref_theme`
6. `try/finally` for all `get_db()` calls
7. `schema.sql` never executed on populated databases
8. API endpoint URLs never renamed without frontend update
9. DOM IDs never renamed without `app.js` update
10. Dual-table authentication (both `users` and `students`)

---

## 📊 SYSTEM STATS

| Metric | Value |
|---|---|
| Backend Lines of Code | ~4,200 |
| Frontend Lines of Code | ~3,400 (JS) + 3,300 (CSS) |
| API Endpoints | ~32 |
| DB Tables | 10 |
| Critical Files | 8 |
| Known Production Bugs | 1 critical, 2 medium |
| Test Coverage | 0% (no test suite) |

---

## 🏗️ GENERATED FILES

### `/docs/` — This directory
All AI documentation files are located here.

### `backend/models/db_utils.py`
Phase 3 stabilization: Safe DB utility wrappers (purely additive).

### `backend/routes/MODULE_BOUNDARIES.py`
Phase 4 preparation: Module boundary contracts and future extraction guide.
```

## docs/REFACTOR_ROADMAP.md
- **Description:** Source code and definitions for `docs/REFACTOR_ROADMAP.md`.

```markdown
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
```

## docs/RISK_ANALYSIS.md
- **Description:** Source code and definitions for `docs/RISK_ANALYSIS.md`.

```markdown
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
```

## docs/RUNTIME_CONTRACTS.md
- **Description:** Source code and definitions for `docs/RUNTIME_CONTRACTS.md`.

```markdown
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
```

## docs/SYSTEM_INVARIANTS.md
- **Description:** Source code and definitions for `docs/SYSTEM_INVARIANTS.md`.

```markdown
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
```

## frontend/static/app.js
- **Description:** Source code and definitions for `frontend/static/app.js`.

```javascript
// ==========================================
// GLOBAL VARIABLES
// ==========================================
//const API = '';
//const API = ''; // moved to api.js
// ==========================================
// INITIALIZATION
// ==========================================


// ==========================================
// TRANSLATION HELPER
// ==========================================
function getLang() {
  return localStorage.getItem('mushref_lang') || 'ar';
}
function t(ar, en) {
  return getLang() === 'ar' ? ar : en;
}
//let TOKEN = localStorage.getItem('mushref_token') || null;
let CURRENT_USER = null;

try {
  const storedUser = localStorage.getItem('mushref_user');
  if (storedUser) {
    CURRENT_USER = JSON.parse(storedUser);
  }
} catch (e) {
  console.error('Error parsing user data:', e);
  localStorage.removeItem('mushref_user');
  CURRENT_USER = null;
}

let currentRole = 'doctor';
window.donutChartInstance = null;
let lineChartInst = null;

// NFC Reader - keyboard input handler
let nfcBuffer = '';
let nfcTimer = null;
let nfcReadingEnabled = false;  // ✅ NFC gate
let sessionTimerInterval = null;
let gateViolationsInterval = null;
let sessionStartTime = null;
let currentSessionId = null;
let _hasPreviousSessionExport = false; // Flag for FIX #1: track if a session was exported

// ✅ Audio context for feedback sounds
let audioCtx = null;
function getAudioCtx() {
  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  return audioCtx;
}
function playBeep(freq, duration, type = 'sine') {
  try {
    const ctx = getAudioCtx();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.type = type;
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0.3, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + duration);
    osc.start();
    osc.stop(ctx.currentTime + duration);
  } catch (e) { console.warn('Audio not available'); }
}
function playSuccess() { playBeep(880, 0.15); setTimeout(() => playBeep(1100, 0.2), 150); }
function playError() { playBeep(300, 0.3, 'sawtooth'); }
function playDuplicate() { playBeep(400, 0.15); setTimeout(() => playBeep(400, 0.15), 200); }
// ==========================================
// THEME ENGINE
// ==========================================
function initTheme() {
  const saved = localStorage.getItem('mushref_theme') || 'dark';
  document.body.classList.toggle('light-theme', saved === 'light');
  updateThemeIcon();
}

function toggleTheme() {
  const isLight = document.body.classList.toggle('light-theme');
  localStorage.setItem('mushref_theme', isLight ? 'light' : 'dark');
  updateThemeIcon();
}

function updateThemeIcon() {
  const btn = document.querySelector('.theme-toggle-btn i');
  if (!btn) return;
  const isLight = document.body.classList.contains('light-theme');
  btn.className = isLight ? 'fas fa-sun' : 'fas fa-moon';

  // Update dropdown icon
  const docIcon = document.getElementById('doc-theme-icon');
  if (docIcon) docIcon.className = isLight ? 'fas fa-sun' : 'fas fa-moon';

  const ssdIcon = document.getElementById('ssd-theme-icon');
  if (ssdIcon) ssdIcon.className = isLight ? 'fas fa-sun' : 'fas fa-moon';

  // Update dropdown text — يعرض الـ mode اللي هيتحول له
  const docText = document.getElementById('doc-theme-text');
  if (docText) {
    docText.textContent = isLight
      ? t('الوضع الليلي', 'Dark Mode')
      : t('الوضع النهاري', 'Light Mode');
  }

  const ssdText = document.getElementById('ssd-theme-text');
  if (ssdText) {
    ssdText.textContent = isLight
      ? t('الوضع الليلي', 'Dark Mode')
      : t('الوضع النهاري', 'Light Mode');
  }
}

// ==========================================
// STUDENT NAVIGATION & DASHBOARD
// ==========================================
let subjectTimeInterval = null;
let subjectTimeSpent = 0; // seconds

function showStudentPage(pageId, el = null) {
  // Clear any active subject timers
  if (subjectTimeInterval) clearInterval(subjectTimeInterval);

  document.querySelectorAll('.student-page').forEach(p => p.classList.remove('active'));
  const target = document.getElementById('page-' + pageId);
  if (target) target.classList.add('active');

  if (el) {
    document.querySelectorAll('.student-sidebar .nav-item').forEach(i => i.classList.remove('active'));
    el.classList.add('active');
  }

  // Update title
  const titleMap = {
    's-overview': t('الرئيسية', 'Home'),
    's-academic': t('لوحة التحكم الأكاديمية', 'Academic Dashboard'),
    's-subject-detail': t('تفاصيل المادة', 'Subject Details'),
    's-gate-attendance': t('حضوري في الجامعة', 'Gate Attendance'),
    's-schedule': t('جدولي', 'Schedule'),
    's-grades': t('درجاتي', 'Grades'),
    's-subjects': t('موادي', 'My Subjects'),
    's-log': t('سجل الحضور', 'Attendance Log'),
    's-drive': t('المواد الأكاديمية', 'Academic Drive')
  };
  const titleEl = document.getElementById('student-page-title');
  if (titleEl) titleEl.textContent = titleMap[pageId] || '';

  if (pageId === 's-academic') loadAcademicDashboard();
  if (pageId === 's-gate-attendance') loadGateAttendance();
  if (pageId === 's-schedule') loadStudentSchedule();
  if (pageId === 's-grades') loadStudentGrades();
  if (pageId === 's-drive') loadStudentDrive();
}

async function loadAcademicDashboard() {
  const container = document.getElementById('academic-subjects-grid');
  if (!container) {
    console.error('Academic dashboard container not found');
    return;
  }

  // Show loading state
  container.innerHTML = `<div style="text-align:center;padding:40px;color:var(--text-muted);">
    <i class="fas fa-spinner fa-spin" style="font-size:24px;margin-bottom:10px;"></i>
    <div>${t('جاري تحميل المواد...', 'Loading subjects...')}</div>
  </div>`;

  try {
    const data = await apiFetch('/dashboard/student/me');

    // Clear loading state
    container.innerHTML = '';

    // Handle different response formats
    const subjectsList = data.subjects || [];

    if (!subjectsList || subjectsList.length === 0) {
      container.innerHTML = `<div style="grid-column:1/-1;text-align:center;padding:40px;color:var(--text-muted);">
        <i class="fas fa-book-open" style="font-size:40px;margin-bottom:16px;display:block;opacity:0.3;"></i>
        <div>${t('لا توجد مواد مسجلة حالياً', 'No registered subjects found')}</div>
      </div>`;
      return;
    }

    // Render each subject card
    const cardsHtml = await Promise.all(subjectsList.map(async s => {
      const subjectName = s.subject || 'Unknown';
      let presentCount = 0;
      let absentCount = 0;
      try {
        const res = await apiFetch(`/dashboard/student/attendance?subject=${encodeURIComponent(subjectName)}`);
        if (res.records) {
          Object.values(res.records).forEach(week => {
            if (week.status === 'present') presentCount++;
            if (week.status === 'absent') absentCount++;
          });
        }
      } catch (e) { console.warn('Failed to load attendance for', subjectName); }

      const total = presentCount + absentCount;
      const rate = total > 0 ? Math.round((presentCount / total) * 100) : 0;
      const rateColor = rate >= 85 ? 'var(--accent-green)' : rate >= 70 ? 'var(--accent-orange)' : 'var(--accent-red)';
      const progressClass = rate >= 85 ? 'fill-green' : rate >= 70 ? 'fill-orange' : 'fill-red';
      const statusText = rate >= 75 ? t('آمن', 'Safe') : t('في خطر', 'At Risk');

      return `
        <div class="subject-card" onclick="openSubjectWeeks('${String(subjectName).replace(/'/g, "\\'")}', ${presentCount}, ${total})" style="cursor:pointer;">
          <div class="subject-header">
            <div>
              <div class="subject-name">${subjectName}</div>
              <div class="subject-doctor">د. محمد أحمد</div>
            </div>
            <div class="subject-rate" style="color:${rateColor};font-size:22px;font-weight:900;">${rate}%</div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill ${progressClass}" style="width:${rate}%"></div>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:11px;color:var(--text-muted);font-weight:700;">
            <span>${t('حاضر: ', 'Present: ')}${presentCount} &nbsp;|&nbsp; ${t('غائب: ', 'Absent: ')}${absentCount}</span>
            <span style="color:${rate >= 75 ? 'var(--accent-green)' : 'var(--accent-red)'}">${statusText}</span>
          </div>
        </div>
      `;
    }));
    container.innerHTML = cardsHtml.join('');

  } catch (e) {
    console.error('loadAcademicDashboard error:', e);
    container.innerHTML = `<div style="grid-column:1/-1;text-align:center;padding:40px;color:var(--accent-red);">
      <i class="fas fa-exclamation-triangle" style="font-size:40px;margin-bottom:16px;"></i>
      <div>${t('فشل تحميل المواد', 'Failed to load subjects')}</div>
      <div style="font-size:12px;color:var(--text-muted);margin-top:8px;">${e.message}</div>
    </div>`;
  }
}

async function openSubjectPage(subjectName) {
  showStudentPage('s-subject-detail');
  document.getElementById('detail-subject-name').textContent = subjectName;
  document.getElementById('detail-subject-doctor').textContent = 'د. محمد أحمد'; // Fallback until API returns it

  // Start timer
  subjectTimeSpent = 0;
  updateSubjectTimerDisplay();
  if (subjectTimeInterval) clearInterval(subjectTimeInterval);
  subjectTimeInterval = setInterval(() => {
    subjectTimeSpent++;
    updateSubjectTimerDisplay();
  }, 1000);

  // Load Data using enhanced function with skeletons
  loadSubjectDataEnhanced(subjectName);
}

function updateSubjectTimerDisplay() {
  const el = document.getElementById('subject-time-spent');
  if (!el) return;
  const m = Math.floor(subjectTimeSpent / 60);
  const s = subjectTimeSpent % 60;
  el.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

// Legacy wrapper - routes to enhanced version
async function loadSubjectData(subjectName) {
  // Delegate to enhanced version which handles skeletons
  await loadSubjectDataEnhanced(subjectName);
}

function renderAttendanceGrid(records) {
  const grid = document.getElementById('detail-attendance-grid');
  let html = '';
  let present = 0;
  let absent = 0;

  for (let w = 1; w <= 14; w++) {
    const rec = records[w] || { status: 'none' };
    let cls = '';
    if (rec.status === 'present') { cls = 'present'; present++; }
    else if (rec.status === 'absent') { cls = 'absent'; absent++; }
    else if (rec.status === 'cancelled') { cls = 'cancelled'; }

    html += `<div class="week-item ${cls}" title="${t('أسبوع ', 'Week ') + w}">${w}</div>`;
  }
  grid.innerHTML = html;
  document.getElementById('detail-present-count').textContent = present;
  document.getElementById('detail-absent-count').textContent = absent;

  // Trend (Random simulation for UI)
  const trendEl = document.getElementById('detail-attendance-trend');
  const isUp = Math.random() > 0.5;
  trendEl.className = `sum-trend ${isUp ? 'up' : 'down'}`;
  trendEl.innerHTML = `<i class="fas fa-arrow-${isUp ? 'up' : 'down'}"></i> <span>${Math.floor(Math.random() * 15)}%</span>`;
}

function renderGradesAndRisk(data, subjectName) {
  // Mapping current DB fields to the new "Super" UI
  // Note: These will be hard-calculated from data
  const attGrade = Math.round((data.attended / (data.total || 1)) * 10);
  const mid = 15; // Simulated if not in DB yet
  const quiz = 8;
  const prac = 9;
  const bonus = 2;
  const total = attGrade + mid + quiz + prac + bonus;

  document.getElementById('grade-attendance').textContent = `${attGrade}/10`;
  document.getElementById('grade-midterm').textContent = `${mid}/20`;
  document.getElementById('grade-quizzes').textContent = `${quiz}/10`;
  document.getElementById('grade-practical').textContent = `${prac}/10`;
  document.getElementById('grade-bonus').textContent = `+${bonus}`;
  document.getElementById('grade-total').textContent = `${total}/50`;

  const predictor = document.getElementById('grade-risk-predictor');
  const isAtRisk = total < 25; // 50% of 50
  predictor.className = `risk-predictor ${isAtRisk ? 'at-risk' : ''}`;
  predictor.innerHTML = isAtRisk ?
    `<i class="fas fa-triangle-exclamation"></i> <span>${t('تحليل المخاطر: الطالب في خطر رسوب!', 'Risk Analysis: Student at risk of failure!')}</span>` :
    `<i class="fas fa-check-circle"></i> <span>${t('تحليل المخاطر: آمن حالياً', 'Risk Analysis: Currently Safe')}</span>`;
}

function renderMaterials(subjectName) {
  const container = document.getElementById('detail-materials-list');
  const materials = [
    { id: 1, name: 'Lecture 01 - Introduction.pdf', type: 'pdf', size: '2.4 MB' },
    { id: 2, name: 'Module 02 - Core Concepts.mp4', type: 'video', size: '45 MB' },
    { id: 3, name: 'Reference Book.pdf', type: 'pdf', size: '12 MB' },
    { id: 4, name: 'Lab Manual.pdf', type: 'pdf', size: '1.1 MB' }
  ];

  // Load viewed state from localStorage
  const viewedKey = `viewed_${subjectName}`;
  const viewed = JSON.parse(localStorage.getItem(viewedKey) || '[]');

  container.innerHTML = materials.map(m => {
    const isViewed = viewed.includes(m.id);
    const icon = m.type === 'pdf' ? 'fa-file-pdf' : 'fa-file-video';
    return `
      <div class="material-item">
        <div class="mat-icon"><i class="fas ${icon}"></i></div>
        <div class="mat-info">
          <div class="mat-name">${m.name}</div>
          <div class="mat-meta">${m.size}</div>
        </div>
        <button class="btn-mark-viewed ${isViewed ? 'viewed' : ''}" onclick="toggleMaterialViewed('${subjectName}', ${m.id}, this)">
          <i class="fas fa-check"></i>
        </button>
      </div>
    `;
  }).join('');

  updateMaterialProgress(subjectName, materials.length, viewed.length);
}

function toggleMaterialViewed(subjectName, id, btn) {
  const viewedKey = `viewed_${subjectName}`;
  let viewed = JSON.parse(localStorage.getItem(viewedKey) || '[]');

  if (viewed.includes(id)) {
    viewed = viewed.filter(v => v !== id);
    btn.classList.remove('viewed');
  } else {
    viewed.push(id);
    btn.classList.add('viewed');
  }

  localStorage.setItem(viewedKey, JSON.stringify(viewed));
  const totalCount = document.querySelectorAll('#detail-materials-list .material-item').length;
  updateMaterialProgress(subjectName, totalCount, viewed.length);
}

function updateMaterialProgress(subjectName, total, viewed) {
  const pct = Math.round((viewed / total) * 100);
  document.getElementById('material-progress-pct').textContent = pct;
  document.getElementById('material-progress-fill').style.width = pct + '%';
}

function renderExams(subjectName) {
  const container = document.getElementById('detail-exams-list');
  const exams = [
    { id: 1, name: 'Midterm Simulation', status: 'Solved', score: '18/20' },
    { id: 2, name: 'Quiz #3 - Live', status: 'Live', score: null }
  ];

  container.innerHTML = exams.map(ex => {
    const isLive = ex.status === 'Live';
    return `
      <div class="exam-item">
        <div class="ex-icon"><i class="fas fa-file-lines"></i></div>
        <div class="ex-info">
          <div class="ex-name">${ex.name}</div>
          <div class="ex-meta">${ex.score ? ex.score : (isLive ? t('متاح الآن', 'Available Now') : t('غير محلول', 'Unsolved'))}</div>
        </div>
        ${isLive ? `<button class="btn-exam-live" onclick="showToast('${t('جاري بدء الاختبار...', 'Starting Exam...')}', 'info')">LIVE</button>` :
        `<i class="fas fa-circle-check" style="color:${ex.status === 'Solved' ? 'var(--accent-green)' : 'var(--text-muted)'}"></i>`}
      </div>
    `;
  }).join('');
}

function updateCompletionCircle(data) {
  const pct = data.total > 0 ? Math.round((data.attended / data.total) * 100) : 0;
  const circle = document.querySelector('#subject-completion-circle .circle');
  const text = document.querySelector('#subject-completion-circle .percentage');
  if (circle) circle.style.strokeDasharray = `${pct}, 100`;
  if (text) text.textContent = `${pct}%`;
}

// ==========================================
// STUDENT SETTINGS DROPDOWN
// ==========================================
function toggleStudentSettingsDropdown(e) {
  if (e) e.stopPropagation();
  const dd = document.getElementById('student-settings-dropdown');
  if (!dd) return;
  dd.classList.toggle('open');
  // Update theme icon
  const icon = document.getElementById('ssd-theme-icon');
  if (icon) {
    const isLight = document.body.classList.contains('light-theme');
    icon.className = isLight ? 'fas fa-sun' : 'fas fa-moon';
  }
}

function toggleStudentLang() {
  const current = getLang();
  setLanguage(current === 'ar' ? 'en' : 'ar');
  const dd = document.getElementById('student-settings-dropdown');
  if (dd) dd.classList.remove('open');
}

// Close dropdown on outside click
document.addEventListener('click', function (e) {
  const sMenu = document.getElementById('student-settings-dropdown');
  const sGear = document.getElementById('student-settings-gear');
  if (sMenu && sMenu.classList.contains('open')) {
    if (!sMenu.contains(e.target) && e.target !== sGear && (!sGear || !sGear.contains(e.target))) {
      sMenu.classList.remove('open');
    }
  }

  const dMenu = document.getElementById('doctor-settings-dropdown');
  const dGear = document.getElementById('doctor-settings-gear');
  if (dMenu && dMenu.classList.contains('open')) {
    if (!dMenu.contains(e.target) && e.target !== dGear && (!dGear || !dGear.contains(e.target))) {
      dMenu.classList.remove('open');
    }
  }
});

// ==========================================
// DOCTOR SETTINGS DROPDOWN
// ==========================================
function toggleDoctorSettingsDropdown(e) {
  if (e) e.stopPropagation();
  const dd = document.getElementById('doctor-settings-dropdown');
  if (!dd) return;
  dd.classList.toggle('open');
  // Update theme icon
  const icon = document.getElementById('doc-theme-icon');
  if (icon) {
    const isLight = document.body.classList.contains('light-theme');
    icon.className = isLight ? 'fas fa-sun' : 'fas fa-moon';
  }
}

function toggleDoctorLang() {
  const current = getLang();
  setLanguage(current === 'ar' ? 'en' : 'ar');
  const dd = document.getElementById('doctor-settings-dropdown');
  if (dd) dd.classList.remove('open');
}

// ==========================================
// STUDENT PROFILE MODAL
// ==========================================
async function openStudentProfileModal() {
  const modal = document.getElementById('student-profile-modal');
  if (!modal) return;
  modal.style.display = 'flex';

  // Load student data
  try {
    const data = await apiFetch('/dashboard/student/me');
    const u = data.user || {};
    document.getElementById('spm-name').textContent = u.name || '';
    document.getElementById('spm-email').textContent = u.email || '';
    document.getElementById('spm-nfc').textContent = u.nfc_uid || t('غير محدد', 'Not set');

    // Avatar: show photo or initials
    const avatarEl = document.getElementById('spm-avatar');
    if (u.photo_url) {
      avatarEl.innerHTML = `<img src="${u.photo_url}" style="width:100%;height:100%;object-fit:cover;">`;
    } else {
      const initials = (u.name || '').split(' ').slice(0, 2).map(w => w[0]).join('');
      avatarEl.innerHTML = '';
      avatarEl.textContent = initials;
    }
  } catch (e) {
    console.error('openStudentProfileModal error:', e);
  }
}

function closeStudentProfileModal() {
  const modal = document.getElementById('student-profile-modal');
  if (modal) modal.style.display = 'none';
}

async function uploadStudentPhoto(input) {
  const file = input.files[0];
  if (!file) return;

  const formData = new FormData();
  formData.append('photo', file);

  try {
    const res = await apiFetch('/dashboard/student/me/photo', {
      method: 'POST',
      body: formData
    });
    if (res.photo_url) {
      // Update avatar in modal
      const avatarEl = document.getElementById('spm-avatar');
      if (avatarEl) {
        avatarEl.innerHTML = `<img src="${res.photo_url}" style="width:100%;height:100%;object-fit:cover;">`;
      }
      // Update sidebar avatar too
      const sidebarAvatar = document.getElementById('student-sidebar-avatar');
      if (sidebarAvatar) {
        sidebarAvatar.innerHTML = `<img src="${res.photo_url}" style="width:100%;height:100%;object-fit:cover;border-radius:50%;">`;
      }
      showToast(t('تم تحديث الصورة بنجاح', 'Photo updated successfully'), 'success');
    }
  } catch (e) {
    console.error('uploadStudentPhoto error:', e);
    showToast(t('فشل تحميل الصورة', 'Failed to upload photo'), 'error');
  }

  // Reset input
  input.value = '';
}

// ==========================================
// API FUNCTIONS
// ==========================================
async function apiFetch(path, options = {}) {
  const headers = {};
  if (!(options.body instanceof FormData)) {
    headers['Content-Type'] = 'application/json';
  }
  if (TOKEN) headers['Authorization'] = `Bearer ${TOKEN}`;

  try {
    const res = await fetch(API + path, { ...options, headers: { ...headers, ...(options.headers || {}) } });

    const contentType = res.headers.get('content-type');
    if (!contentType || !contentType.includes('application/json')) {
      console.warn(`[API Warning] Server returned non-JSON for ${path}`);
      throw new Error('Server error (Check console)');
    }

    const data = await res.json();
    if (!res.ok) throw new Error(data.message || `HTTP ${res.status}`);
    return data;
  } catch (e) {
    console.error('[API Error]', path, e.message);
    throw e;
  }
}

// ==========================================
// DATA FLOW & ACTIONS (PHASE 6)
// ==========================================

// API Wrappers for Subject Pages
async function getAttendance(subjectId) {
  try {
    const data = await apiFetch(`/dashboard/student/attendance?subject=${encodeURIComponent(subjectId)}`);
    return data.records || {};
  } catch (error) {
    console.error('getAttendance error:', error);
    throw error;
  }
}

async function getGrades(studentId) {
  try {
    const data = await apiFetch(`/dashboard/student/grades`);
    // Filter grades for specific student if needed
    const grades = data.grades || [];
    return grades.filter(g => g.student_id == studentId) || [];
  } catch (error) {
    console.error('getGrades error:', error);
    throw error;
  }
}

async function getMaterials(subjectId) {
  try {
    // Simulated endpoint - replace with actual when available
    // For now, we'll use a placeholder that returns mock data
    // In a real implementation, this would be: await apiFetch(`/dashboard/subjects/${subjectId}/materials`);
    return [
      { id: 1, name: 'Lecture 01 - Introduction.pdf', type: 'pdf', size: '2.4 MB', uploaded_at: '2026-04-01' },
      { id: 2, name: 'Module 02 - Core Concepts.mp4', type: 'video', size: '45 MB', uploaded_at: '2026-04-05' },
      { id: 3, name: 'Reference Book.pdf', type: 'pdf', size: '12 MB', uploaded_at: '2026-04-10' },
      { id: 4, name: 'Lab Manual.pdf', type: 'pdf', size: '1.1 MB', uploaded_at: '2026-04-12' }
    ];
  } catch (error) {
    console.error('getMaterials error:', error);
    throw error;
  }
}

async function getExams(subjectId) {
  try {
    // Simulated endpoint - replace with actual when available
    // For now, we'll use a placeholder that returns mock data
    // In a real implementation, this would be: await apiFetch(`/dashboard/subjects/${subjectId}/exams`);
    return [
      { id: 1, name: 'Midterm Simulation', status: 'Solved', score: '18/20', date: '2026-05-02' },
      { id: 2, name: 'Quiz #3 - Live', status: 'Live', score: null, date: '2026-04-25' },
      { id: 3, name: 'Final Exam', status: 'Upcoming', score: null, date: '2026-06-15' }
    ];
  } catch (error) {
    console.error('getExams error:', error);
    throw error;
  }
}

// Skeleton Loading Functions - with fallback visuals
function showAttendanceSkeleton() {
  const grid = document.getElementById('detail-attendance-grid');
  if (!grid) return;

  // Show 14 skeleton week items with inline CSS for pulse animation
  let html = '';
  for (let w = 1; w <= 14; w++) {
    html += `<div style="height:40px;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:8px;display:flex;align-items:center;justify-content:center;">
      <div style="width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,0.1);animation:pulse 1.5s infinite;"></div>
    </div>`;
  }
  grid.innerHTML = html;
}

function showGradesSkeleton() {
  const container = document.querySelector('.grades-risk-system');
  if (!container) return;

  // Show skeleton rows
  container.innerHTML = `
    <div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">
      <div style="width:80px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
      <div style="width:50px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
    </div>
    <div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">
      <div style="width:80px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
      <div style="width:50px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
    </div>
    <div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">
      <div style="width:80px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
      <div style="width:50px;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;animation:pulse 1.5s infinite;"></div>
    </div>
  `;
}

function showMaterialsSkeleton() {
  const container = document.getElementById('detail-materials-list');
  if (!container) return;

  container.innerHTML = Array(4).fill(`
    <div style="display:flex;align-items:center;gap:12px;padding:12px;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:12px;margin-bottom:8px;">
      <div style="width:36px;height:36px;background:rgba(255,255,255,0.1);border-radius:8px;animation:pulse 1.5s infinite;"></div>
      <div style="flex:1;">
        <div style="width:70%;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;margin-bottom:6px;animation:pulse 1.5s infinite;"></div>
        <div style="width:40%;height:10px;background:rgba(255,255,255,0.08);border-radius:4px;animation:pulse 1.5s infinite;"></div>
      </div>
    </div>
  `).join('');
}

function showExamsSkeleton() {
  const container = document.getElementById('detail-exams-list');
  if (!container) return;

  container.innerHTML = Array(3).fill(`
    <div style="display:flex;align-items:center;gap:12px;padding:12px;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:12px;margin-bottom:8px;">
      <div style="width:36px;height:36px;background:rgba(255,255,255,0.1);border-radius:8px;animation:pulse 1.5s infinite;"></div>
      <div style="flex:1;">
        <div style="width:60%;height:12px;background:rgba(255,255,255,0.1);border-radius:4px;margin-bottom:6px;animation:pulse 1.5s infinite;"></div>
        <div style="width:30%;height:10px;background:rgba(255,255,255,0.08);border-radius:4px;animation:pulse 1.5s infinite;"></div>
      </div>
    </div>
  `).join('');
}

function showCompletionSkeleton() {
  const circle = document.querySelector('#subject-completion-circle .circle');
  const percentage = document.querySelector('#subject-completion-circle .percentage');
  const timeSpent = document.getElementById('subject-time-spent');

  if (circle) {
    circle.style.strokeDasharray = '0, 100';
    circle.style.stroke = 'rgba(255,255,255,0.1)';
  }
  if (percentage) {
    percentage.textContent = '—';
    percentage.style.animation = 'pulse 1.5s infinite';
  }
  if (timeSpent) {
    timeSpent.textContent = '00:00';
  }
}

// Subject Detail Enhancements with Real-time Calculations
async function loadSubjectDataEnhanced(subjectName) {
  try {
    // Show skeletons while loading
    showAttendanceSkeleton();
    showGradesSkeleton();
    showMaterialsSkeleton();
    showExamsSkeleton();
    showCompletionSkeleton();

    // Fetch all data in parallel
    const [attendanceData, gradesData, materialsData, examsData, studentData] = await Promise.all([
      getAttendance(subjectName),
      apiFetch('/dashboard/student/me'), // Gets student info and grades
      getMaterials(subjectName),
      getExams(subjectName),
      apiFetch(`/dashboard/student/me`) // For general student data
    ]);

    // Hide skeletons and render real data
    renderAttendanceGrid(attendanceData.records || {});
    renderGradesAndRiskEnhanced(gradesData.subjects || [], subjectName);
    renderMaterialsEnhanced(materialsData);
    renderExamsEnhanced(examsData);
    updateCompletionCircleEnhanced(gradesData.subjects || [], subjectName);
    updateSubjectInfoEnhanced(studentData);

  } catch (error) {
    console.error('loadSubjectDataEnhanced error:', error);
    showToast(t('فشل في تحميل بيانات المادة', 'Failed to load subject data'), 'error');
  }
}

function renderGradesAndRiskEnhanced(subjectsArray, subjectName) {
  const subjectData = subjectsArray.find(s => s.subject === subjectName) || {};

  // Calculate attendance grade (out of 10)
  const attGrade = Math.round((subjectData.attended / (subjectData.total || 1)) * 10);
  const mid = 15; // Placeholder - would come from grades API
  const quiz = 8;
  const prac = 9;
  const bonus = 2;
  const total = attGrade + mid + quiz + prac + bonus;

  document.getElementById('grade-attendance').textContent = `${attGrade}/10`;
  document.getElementById('grade-midterm').textContent = `${mid}/20`;
  document.getElementById('grade-quizzes').textContent = `${quiz}/10`;
  document.getElementById('grade-practical').textContent = `${prac}/10`;
  document.getElementById('grade-bonus').textContent = `+${bonus}`;
  document.getElementById('grade-total').textContent = `${total}/50`;

  const predictor = document.getElementById('grade-risk-predictor');
  const isAtRisk = total < 25; // 50% of 50
  predictor.className = `risk-predictor ${isAtRisk ? 'at-risk' : ''}`;
  predictor.innerHTML = isAtRisk ?
    `<i class="fas fa-triangle-exclamation"></i> <span>${t('تحليل المخاطر: الطالب في خطر رسوب!', 'Risk Analysis: Student at risk of failure!')}</span>` :
    `<i class="fas fa-check-circle"></i> <span>${t('تحليل المخاطر: آمن حالياً', 'Risk Analysis: Currently Safe')}</span>`;
}

function renderMaterialsEnhanced(materialsArray) {
  const container = document.getElementById('detail-materials-list');
  if (!container) return;

  const viewedKey = `viewed_${document.getElementById('detail-subject-name')?.textContent || 'default'}`;
  const viewed = JSON.parse(localStorage.getItem(viewedKey) || '[]');

  container.innerHTML = materialsArray.map(m => {
    const isViewed = viewed.includes(m.id);
    const icon = m.type === 'pdf' ? 'fa-file-pdf' : 'fa-file-video';
    return `
      <div class="material-item">
        <div class="mat-icon"><i class="fas ${icon}"></i></div>
        <div class="mat-info">
          <div class="mat-name">${m.name}</div>
          <div class="mat-meta">${m.size} · ${m.uploaded_at}</div>
        </div>
        <button class="btn-mark-viewed ${isViewed ? 'viewed' : ''}" onclick="toggleMaterialViewedEnhanced('${m.id}', this)">
          <i class="fas fa-check"></i>
        </button>
      </div>
    `;
  }).join('');

  updateMaterialProgressEnhanced(materialsArray.length, viewed.length);
}

function toggleMaterialViewedEnhanced(id, btn) {
  const subjectName = document.getElementById('detail-subject-name')?.textContent || 'default';
  const viewedKey = `viewed_${subjectName}`;
  let viewed = JSON.parse(localStorage.getItem(viewedKey) || '[]');

  if (viewed.includes(id)) {
    viewed = viewed.filter(v => v !== id);
    btn.classList.remove('viewed');
  } else {
    viewed.push(id);
    btn.classList.add('viewed');
  }

  localStorage.setItem(viewedKey, JSON.stringify(viewed));
  const totalCount = document.querySelectorAll('#detail-materials-list .material-item').length;
  updateMaterialProgressEnhanced(totalCount, viewed.length);
}

function updateMaterialProgressEnhanced(total, viewed) {
  const pct = Math.round((viewed / total) * 100);
  document.getElementById('material-progress-pct').textContent = pct;
  document.getElementById('material-progress-fill').style.width = pct + '%';
}

function renderExamsEnhanced(examsArray) {
  const container = document.getElementById('detail-exams-list');
  if (!container) return;

  container.innerHTML = examsArray.map(ex => {
    const isLive = ex.status === 'Live';
    const isCompleted = ex.status === 'Completed' || ex.status === 'Solved';
    const isUpcoming = ex.status === 'Upcoming';

    return `
      <div class="exam-item">
        <div class="ex-icon"><i class="fas fa-file-lines"></i></div>
        <div class="ex-info">
          <div class="ex-name">${ex.name}</div>
          <div class="ex-meta">
            ${isLive ? t('متاح الآن', 'Available Now') :
        isCompleted ? `${ex.score || '—'}` :
          isUpcoming ? t('قريباً', 'Coming Soon') :
            t('غير محلول', 'Unsolved')}
          </div>
        </div>
        ${isLive ?
        `<button class="btn-exam-live" onclick="startExamSimulation(${ex.id})">${t('ابدأ الآن', 'Start Now')}</button>` :
        `<button class="btn-exam-practice" onclick="practiceExam(${ex.id})">${t('التدريب', 'Practice')}</button>`}
      </div>
    `;
  }).join('');
}

function startExamSimulation(examId) {
  showToast(t('جاري بدء محاكاة الاختبار...', 'Starting exam simulation...'), 'info');
  // Simulated exam logic would go here
}

function practiceExam(examId) {
  showToast(t('جاري opening وضع التدريب...', 'Opening practice mode...'), 'info');
  // Simulated practice logic would go here
}

function updateCompletionCircleEnhanced(subjectsArray, subjectName) {
  const subjectData = subjectsArray.find(s => s.subject === subjectName) || {};
  const pct = subjectData.total > 0 ? Math.round((subjectData.attended / subjectData.total) * 100) : 0;

  const circle = document.querySelector('#subject-completion-circle .circle');
  const text = document.querySelector('#subject-completion-circle .percentage');

  if (circle) circle.style.strokeDasharray = `${pct}, 100`;
  if (text) text.textContent = `${pct}%`;
}

function updateSubjectInfoEnhanced(studentData) {
  // Update doctor name if available
  const doctorNameEl = document.getElementById('detail-subject-doctor');
  if (doctorNameEl && studentData.user) {
    doctorNameEl.textContent = studentData.user.name || 'د. محمد أحمد';
  }

  // Update subjects list in header if needed
  // This would typically come from the student data
}

// ==========================================
// DOCTOR DASHBOARD MODULARIZATION (PHASE 5)
// ==========================================

// ==========================================
// DOCTOR DASHBOARD MODULARIZATION
// ==========================================
let SELECTED_SUBJECT = '';

async function onGlobalSubjectChange(val) {
  SELECTED_SUBJECT = val;
  showToast(`${t('تصفية البيانات لمادة: ', 'Filtering data for: ')} ${val || t('جميع المواد', 'All Subjects')}`, 'info');

  // Refresh all active components
  loadDashboardData();

  // If on grades page, reload grades
  if (document.getElementById('page-grades').classList.contains('active')) {
    loadGrades(val);
  }
}

function updateGlobalSubjectDropdown(subjects) {
  const select = document.getElementById('global-subject-filter');
  if (!select) return;
  const current = select.value;
  select.innerHTML = `<option value="">${t('جميع المواد', 'All Subjects')}</option>` +
    subjects.map(s => `<option value="${s}" ${s === current ? 'selected' : ''}>${s}</option>`).join('');
}

// Override loadDashboardData to include subject filtering logic
const originalLoadDashboardData = loadDashboardData;
loadDashboardData = async function () {
  await refreshCurrentUser();
  if (CURRENT_USER && CURRENT_USER.subjects) {
    updateGlobalSubjectDropdown(CURRENT_USER.subjects);
  }

  // ✅ FIX BUG 1: Populate session subject dropdown AFTER refreshCurrentUser completes
  populateSessionSubjects();

  // Set session dropdown from global filter if a subject was previously selected
  const sessionSelect = document.getElementById('session-subject-select');
  if (sessionSelect && SELECTED_SUBJECT) {
    sessionSelect.value = SELECTED_SUBJECT;
  }

  await Promise.all([
    renderDoctorStats(),
    loadAbsentToday(),
    loadLiveAttendance(),
    loadStudents(),
    loadReportsData(),
    loadDoctorWarnings()
  ]);
  initCharts();
};

// ==========================================
// DOCTOR DASHBOARD ACTIONS (PHASE 5)
// ==========================================

// Bulk Mark Present - marks all students as present for current session
async function bulkMarkPresent() {
  const subject = SELECTED_SUBJECT || document.getElementById('session-subject-select')?.value;
  if (!subject) {
    showToast(t('يرجى اختيار مادة أولاً', 'Please select a subject first'), 'warning');
    return;
  }

  // Check if session is active
  try {
    const sessionRes = await apiFetch('/dashboard/current-session');
    if (!sessionRes.session_id) {
      showToast(t('لا توجد جلسة نشطة', 'No active session'), 'warning');
      return;
    }

    // Get all students for this doctor's subjects
    const studentsRes = await apiFetch('/dashboard/students');
    const students = studentsRes || [];

    if (students.length === 0) {
      showToast(t('لا يوجد طلاب لتسجيل حضورهم', 'No students to mark'), 'warning');
      return;
    }

    // Show confirmation
    const confirmMsg = t(`تسجيل حضور ${students.length} طالب في مادة "${subject}"؟`, `Mark attendance for ${students.length} students in "${subject}"?`);
    if (!confirm(confirmMsg)) return;

    let successCount = 0;
    let failCount = 0;

    // Mark each student present
    for (const student of students) {
      try {
        await apiFetch('/nfc/scan', {
          method: 'POST',
          body: JSON.stringify({
            nfc_uid: student.nfc_uid || `BULK_${student.id}`,
            session_id: sessionRes.session_id
          })
        });
        successCount++;
      } catch (e) {
        failCount++;
      }
    }

    if (failCount === 0) {
      showToast(t(`✅ تم تسجيل حضور ${successCount} طالب`, `✅ Marked ${successCount} students present`), 'success');
    } else {
      showToast(t(`⚠️ سجل الحضور: ${successCount}, فشل: ${failCount}`, `Attendance marked: ${successCount}, failed: ${failCount}`), 'warning');
    }

    // Refresh live attendance
    loadLiveAttendance();
    loadStats();

  } catch (e) {
    console.error('bulkMarkPresent error:', e);
    showToast(t('فشل في تسجيل الحضور الجماعي', 'Bulk attendance failed'), 'error');
  }
}

// Subject Performance Chart - shows grades distribution per subject
function renderSubjectPerformanceChart() {
  const container = document.getElementById('subject-performance-chart');
  if (!container) return;

  // This would be populated from /dashboard/stats or a dedicated endpoint
  // For now, show placeholder
  container.innerHTML = `
    <div style="text-align:center;padding:40px;color:var(--text-muted);">
      <i class="fas fa-chart-line" style="font-size:40px;margin-bottom:16px;display:block;opacity:0.3;"></i>
      ${t('جاري تحميل بيانات التحليل...', 'Loading analytics data...')}
    </div>
  `;
}

// Initialize doctor dashboard controllers
function initDoctorControllers() {
  // Add bulk action button listener
  const bulkBtn = document.getElementById('btn-bulk-present');
  if (bulkBtn) {
    bulkBtn.onclick = bulkMarkPresent;
  }
}

// ==========================================
// PERSISTENCE & SECURITY (PHASE 7)
// ==========================================

// JWT Token Refresh - keeps session alive during long usage
let jwtRefreshInterval = null;
const JWT_REFRESH_INTERVAL = 25 * 60 * 1000; // 25 minutes (JWT typical expiry is 30 min)

function startJWTRefresh() {
  if (jwtRefreshInterval) clearInterval(jwtRefreshInterval);

  jwtRefreshInterval = setInterval(async () => {
    if (!TOKEN) return;

    try {
      // Call a lightweight endpoint to verify token is still valid
      const res = await apiFetch('/dashboard/me');
      console.log('[JWT] Token refreshed successfully');

      // Optionally extend session on server side if endpoint supports it
    } catch (e) {
      console.warn('[JWT] Token refresh failed:', e.message);
      // If unauthorized, prompt re-login
      if (e.message?.includes('401') || e.message?.includes('مش')) {
        showToast(t('انتهت الجلسة، يرجى تسجيل الدخول مرة أخرى', 'Session expired, please login again'), 'warning');
        doLogout();
      }
    }
  }, JWT_REFRESH_INTERVAL);
}

function stopJWTRefresh() {
  if (jwtRefreshInterval) {
    clearInterval(jwtRefreshInterval);
    jwtRefreshInterval = null;
  }
}

// Skeleton loading helper
function showSkeleton(containerId) {
  const container = document.getElementById(containerId);
  if (!container) return;
  container.innerHTML = `<div class="skeleton-loader"></div>`.repeat(3);
}

// ==========================================
// AUTH FUNCTIONS
// ==========================================
function setRole(role) {
  currentRole = role;
  document.querySelectorAll('.role-tab').forEach((t, i) => {
    t.classList.toggle('active', (i === 0 && role === 'doctor') || (i === 1 && role === 'student'));
  });
}

async function doLogin() {
  const email = document.getElementById('username-input').value.trim();
  const pass = document.getElementById('password-input').value;
  if (!email || !pass) { showToast('يرجى إدخال البريد الإلكتروني وكلمة المرور', 'error'); return; }

  const btn = document.querySelector('.btn-login');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جارٍ التحقق...';

  try {
    const data = await apiFetch('/auth/login', {
      method: 'POST',
      body: JSON.stringify({
        email,
        password: pass,
        role: currentRole
      })
    });

    TOKEN = data.token;
    CURRENT_USER = { name: data.name, role: data.role };
    localStorage.setItem('mushref_token', TOKEN);
    localStorage.setItem('mushref_user', JSON.stringify(CURRENT_USER));
    document.getElementById('login-page').style.display = 'none';

    if (data.role === 'student') {
      document.getElementById('student-page').style.display = 'block';
      showStudentPage('s-overview');
      loadStudentDashboard();
    } else {
      document.getElementById('dashboard-page').style.display = 'block';
      updateUserCard(data.name, data.role);
      await loadDashboardData();
      promptAttendanceSession();
      initDoctorControllers(); // Initialize doctor dashboard controls
    }

    // Start JWT token refresh for long sessions
    startJWTRefresh();

    showToast(`أهلاً ${data.name}! 🎉`, 'success');
  } catch (e) {
    showToast(e.message || 'خطأ في تسجيل الدخول', 'error');
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-arrow-right-to-bracket"></i> تسجيل الدخول';
  }
}

// ✅ Req #4: Prompt attendance session after doctor login
async function promptAttendanceSession() {
  try {
    const sessionRes = await apiFetch('/dashboard/current-session');
    
    // ✅ FIX BUG 1: Session Ownership Validation
    const isOwner = sessionRes.doctor_id && CURRENT_USER && String(sessionRes.doctor_id) === String(CURRENT_USER.id);
    
    if (sessionRes.session_id && isOwner) {
      // Session already open and owned by current doctor — resume it
      currentSessionId = sessionRes.session_id;
      sessionStartTime = new Date(sessionRes.started_at);
      nfcReadingEnabled = true;
      document.getElementById('btn-start-session').style.display = 'none';
      document.getElementById('btn-stop-session').style.display = '';
      document.getElementById('session-timer').style.display = '';
      
      const subjectSelect = document.getElementById('session-subject-select');
      if (subjectSelect) {
        subjectSelect.value = sessionRes.subject || '';
        subjectSelect.disabled = true;
      }
      SELECTED_SUBJECT = sessionRes.subject || '';

      const statusDot = document.querySelector('#session-status i');
      if (statusDot) statusDot.style.color = 'var(--accent-green)';
      document.getElementById('session-status-text').textContent = t('جلسة نشطة — ', 'Active Session — ') + (sessionRes.subject || '');
      sessionTimerInterval = setInterval(updateSessionTimer, 1000);
      showToast(t('📡 تم استئناف الجلسة المفتوحة — قراءة NFC مفعلة', '📡 Open session resumed — NFC reading enabled'), 'info');
    } else {
      // No active session or session belongs to someone else
      if (sessionRes.session_id && !isOwner) {
        console.warn('Session belongs to a different doctor. Ignoring auto-resume.');
      }
      
      // ✅ FIX BUG 2: Correct Dropdown State
      const subjectSelect = document.getElementById('session-subject-select');
      if (subjectSelect) {
        subjectSelect.disabled = false; // Unlock dropdown to allow switching subjects
      }
      
      // Show prompt to start attendance registration
      const subjects = CURRENT_USER?.subjects || [];
      if (subjects.length > 0) {
        showToast(t('👋 مرحباً! اختر المادة وابدأ جلسة الحضور', '👋 Welcome! Select a subject and start the session'), 'info');
        // Highlight the session control bar to draw attention
        const bar = document.getElementById('session-control-bar');
        if (bar) {
          bar.style.animation = 'none';
          bar.offsetHeight; // trigger reflow
          bar.style.animation = 'pulseHighlight 2s ease-in-out 2';
        }
      }
    }
  } catch (e) {
    console.warn('promptAttendanceSession:', e.message);
  }
}

// ==========================================
// ✅ FORGET PASSWORD — Complete Flow (Req #5)
// ==========================================
let forgotEmail = '';
let forgotResetToken = '';
let forgotOTPMethod = 'email';
let otpCountdownInterval = null;

function openForgotPassword() {
  const modal = document.getElementById('forgot-password-modal');
  modal.style.display = 'flex';
  // Reset to step 1
  showForgotStep(1);
  // Clear all fields
  document.getElementById('forgot-email').value = '';
  document.getElementById('forgot-phone').value = '';
  document.querySelectorAll('.otp-box').forEach(b => { b.value = ''; b.classList.remove('filled', 'error'); });
  document.getElementById('forgot-new-password').value = '';
  document.getElementById('forgot-confirm-password').value = '';
  // Reset method selection to email
  selectOTPMethod('email');
  forgotEmail = '';
  forgotResetToken = '';
  // Focus email input
  setTimeout(() => document.getElementById('forgot-email').focus(), 300);
}

function closeForgotPassword() {
  document.getElementById('forgot-password-modal').style.display = 'none';
  if (otpCountdownInterval) clearInterval(otpCountdownInterval);
}

function showForgotStep(step) {
  document.querySelectorAll('.forgot-step').forEach(s => s.classList.remove('active'));
  const target = document.getElementById('forgot-step-' + step);
  if (target) target.classList.add('active');
}

function selectOTPMethod(method) {
  forgotOTPMethod = method;
  // Update radio buttons
  document.querySelectorAll('input[name="otp_method"]').forEach(r => r.checked = (r.value === method));
  // Update card selection
  document.querySelectorAll('.otp-method-card').forEach(c => c.classList.remove('selected'));
  const selectedRadio = document.querySelector(`input[name="otp_method"][value="${method}"]`);
  if (selectedRadio) selectedRadio.closest('.otp-method-card').classList.add('selected');
  // Show/hide phone input
  const phoneRow = document.getElementById('forgot-phone-row');
  if (phoneRow) {
    phoneRow.style.display = (method === 'sms' || method === 'whatsapp') ? 'block' : 'none';
  }
}

// ── Send OTP ──
async function sendOTP() {
  const email = document.getElementById('forgot-email').value.trim();
  const phone = document.getElementById('forgot-phone').value.trim();

  if (!email) {
    showToast('يرجى إدخال البريد الإلكتروني', 'error');
    return;
  }

  if ((forgotOTPMethod === 'sms' || forgotOTPMethod === 'whatsapp') && !phone) {
    showToast('يرجى إدخال رقم الهاتف', 'error');
    return;
  }

  const btn = document.getElementById('forgot-send-btn');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الإرسال...';

  try {
    const res = await apiFetch('/auth/forgot-password', {
      method: 'POST',
      body: JSON.stringify({
        email: email,
        delivery_method: forgotOTPMethod,
        phone: phone
      })
    });

    forgotEmail = email;

    // Update step 2 description
    const methodNames = { email: 'البريد الإلكتروني', sms: 'رسالة SMS', whatsapp: 'واتساب' };
    document.getElementById('forgot-step2-desc').textContent =
      `تم إرسال رمز مكون من 6 أرقام عبر ${methodNames[forgotOTPMethod] || forgotOTPMethod}`;

    showToast(res.message || 'تم إرسال رمز التحقق', 'success');
    showForgotStep(2);

    // Start countdown
    startOTPCountdown();

    // Focus first OTP box
    setTimeout(() => document.querySelector('.otp-box[data-index="0"]').focus(), 300);

  } catch (e) {
    showToast(e.message || 'فشل إرسال رمز التحقق', 'error');
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-paper-plane"></i> <span>إرسال رمز التحقق</span>';
  }
}

// ── Resend OTP ──
async function resendOTP() {
  // Clear OTP boxes
  document.querySelectorAll('.otp-box').forEach(b => { b.value = ''; b.classList.remove('filled', 'error'); });
  // Call sendOTP logic again
  const email = forgotEmail;
  const phone = document.getElementById('forgot-phone').value.trim();

  const btn = document.getElementById('resend-otp-btn');
  btn.disabled = true;

  try {
    await apiFetch('/auth/forgot-password', {
      method: 'POST',
      body: JSON.stringify({
        email: email,
        delivery_method: forgotOTPMethod,
        phone: phone
      })
    });
    showToast('✅ تم إعادة إرسال الرمز بنجاح', 'success');
    startOTPCountdown();
    setTimeout(() => document.querySelector('.otp-box[data-index="0"]').focus(), 200);
  } catch (e) {
    showToast(e.message || 'فشل إعادة الإرسال', 'error');
    btn.disabled = false;
  }
}

// ── OTP Countdown Timer ──
function startOTPCountdown() {
  if (otpCountdownInterval) clearInterval(otpCountdownInterval);
  let seconds = 300; // 5 minutes
  const countdownEl = document.getElementById('otp-countdown');
  const resendBtn = document.getElementById('resend-otp-btn');
  if (resendBtn) resendBtn.disabled = true;

  otpCountdownInterval = setInterval(() => {
    seconds--;
    if (seconds <= 0) {
      clearInterval(otpCountdownInterval);
      countdownEl.textContent = '0:00';
      if (resendBtn) resendBtn.disabled = false;
      showToast('⏰ انتهت صلاحية الرمز. أعد الإرسال.', 'warning');
      return;
    }
    const m = Math.floor(seconds / 60);
    const s = seconds % 60;
    countdownEl.textContent = `${m}:${String(s).padStart(2, '0')}`;

    // Enable resend after 60 seconds
    if (seconds <= 240 && resendBtn) resendBtn.disabled = false;
  }, 1000);
}

// ── OTP Input Handlers ──
function otpInputHandler(input) {
  const val = input.value;
  // Allow only digits
  if (val && !/^\d$/.test(val)) {
    input.value = '';
    return;
  }
  if (val) {
    input.classList.add('filled');
    input.classList.remove('error');
    // Move to next box
    const idx = parseInt(input.getAttribute('data-index'));
    const next = document.querySelector(`.otp-box[data-index="${idx + 1}"]`);
    if (next) next.focus();
  } else {
    input.classList.remove('filled');
  }
}

function otpKeyHandler(e, input) {
  const idx = parseInt(input.getAttribute('data-index'));
  // Backspace → move to previous box
  if (e.key === 'Backspace' && !input.value) {
    const prev = document.querySelector(`.otp-box[data-index="${idx - 1}"]`);
    if (prev) {
      prev.focus();
      prev.value = '';
      prev.classList.remove('filled');
    }
  }
  // Enter → verify if all filled
  if (e.key === 'Enter') {
    verifyOTP();
  }
}

function getOTPValue() {
  return Array.from(document.querySelectorAll('.otp-box')).map(b => b.value).join('');
}

// ── Verify OTP ──
async function verifyOTP() {
  const otp = getOTPValue();

  if (otp.length !== 6) {
    showToast('يرجى إدخال الرمز المكون من 6 أرقام', 'error');
    document.querySelectorAll('.otp-box').forEach(b => {
      if (!b.value) b.classList.add('error');
    });
    return;
  }

  const btn = document.getElementById('forgot-verify-btn');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري التحقق...';

  try {
    const res = await apiFetch('/auth/verify-otp', {
      method: 'POST',
      body: JSON.stringify({
        email: forgotEmail,
        otp: otp
      })
    });

    forgotResetToken = res.reset_token;
    showToast(res.message || 'تم التحقق بنجاح!', 'success');

    // Stop countdown
    if (otpCountdownInterval) clearInterval(otpCountdownInterval);

    // Move to step 3
    showForgotStep(3);
    setTimeout(() => document.getElementById('forgot-new-password').focus(), 300);

  } catch (e) {
    showToast(e.message || 'رمز التحقق غير صحيح', 'error');
    // Shake OTP boxes
    document.querySelectorAll('.otp-box').forEach(b => {
      b.classList.add('error');
      b.classList.remove('filled');
    });
    // Clear after shake animation
    setTimeout(() => {
      document.querySelectorAll('.otp-box').forEach(b => {
        b.value = '';
        b.classList.remove('error');
      });
      document.querySelector('.otp-box[data-index="0"]').focus();
    }, 500);
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-check-circle"></i> <span>تحقق من الرمز</span>';
  }
}

// ── Reset Password ──
async function doResetPassword() {
  const newPass = document.getElementById('forgot-new-password').value;
  const confirmPass = document.getElementById('forgot-confirm-password').value;

  if (!newPass) {
    showToast('يرجى إدخال كلمة المرور الجديدة', 'error');
    return;
  }

  if (newPass.length < 3) {
    showToast('كلمة المرور يجب أن تكون 3 أحرف على الأقل', 'error');
    return;
  }

  if (newPass !== confirmPass) {
    showToast('كلمة المرور غير متطابقة', 'error');
    return;
  }

  const btn = document.getElementById('forgot-reset-btn');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري التغيير...';

  try {
    const res = await apiFetch('/auth/reset-password', {
      method: 'POST',
      body: JSON.stringify({
        reset_token: forgotResetToken,
        new_password: newPass
      })
    });

    showToast(res.message || 'تم تغيير كلمة المرور بنجاح!', 'success');

    // Move to success step
    showForgotStep(4);

  } catch (e) {
    showToast(e.message || 'فشل تغيير كلمة المرور', 'error');
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-check"></i> <span>تغيير كلمة المرور</span>';
  }
}

// ==========================================
// ── BUG #2 FIX: Guarded Logout
// ── If an active session exists, show confirmation modal
// ── before logging out. No session → logout immediately.
// ==========================================
function doLogout() {
  if (currentSessionId && nfcReadingEnabled) {
    // Active session WITH NFC reading ON — show guard modal
    _showLogoutGuardModal();
    return;
  }
  _performLogout();
}

function _performLogout() {
  // ── Stop all timers / intervals ──
  clearInterval(sessionTimerInterval);
  sessionTimerInterval = null;
  sessionStartTime = null;
  currentSessionId = null;
  nfcReadingEnabled = false;
  stopJWTRefresh();

  // ── Clear all auth state ──
  TOKEN = null;
  CURRENT_USER = null;
  localStorage.removeItem('mushref_token');
  localStorage.removeItem('mushref_user');
  // NOTE: Do NOT clear mushref_lang or mushref_theme — user preferences

  // ── Reset UI ──
  document.getElementById('dashboard-page').style.display = 'none';
  document.getElementById('student-page').style.display = 'none';
  document.getElementById('login-page').style.display = 'flex';
  document.getElementById('username-input').value = '';
  document.getElementById('password-input').value = '';

  // ── Remove guard modal if open ──
  const guardModal = document.getElementById('logout-guard-modal');
  if (guardModal) guardModal.remove();
}

function _showLogoutGuardModal() {
  // Remove any existing guard modal
  const existing = document.getElementById('logout-guard-modal');
  if (existing) existing.remove();

  const modal = document.createElement('div');
  modal.id = 'logout-guard-modal';
  modal.style.cssText = [
    'position:fixed', 'inset:0', 'z-index:99999',
    'background:rgba(0,0,0,0.75)',
    'display:flex', 'align-items:center', 'justify-content:center',
    'font-family:Cairo,sans-serif'
  ].join(';');

  const subject = document.getElementById('session-subject-select')?.value ||
    document.getElementById('session-status-text')?.textContent || '—';

  modal.innerHTML = `
    <div style="background:var(--bg-card,#1a1f35);border:1px solid rgba(255,160,0,0.4);
                border-radius:18px;padding:36px 32px;max-width:440px;width:90%;text-align:center;
                box-shadow:0 20px 60px rgba(0,0,0,0.6);">
      <div style="font-size:44px;margin-bottom:12px;">⚠️</div>
      <h2 style="color:#ffb300;font-size:18px;font-weight:800;margin-bottom:10px;">
        ${t('لديك جلسة نشطة', 'You have an active session running')}
      </h2>
      <p style="color:var(--text-secondary,#8b99b8);font-size:14px;line-height:1.7;margin-bottom:24px;">
        ${t(
    'هل تريد إنهاء الجلسة وتصدير ملف الحضور قبل تسجيل الخروج؟',
    'Do you want to end the session and export the attendance file before logging out?'
  )}
      </p>
      <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
        <button id="logout-guard-yes"
          style="background:linear-gradient(135deg,#00e676,#00b248);color:#000;
                 border:none;border-radius:10px;padding:12px 24px;font-size:14px;
                 font-weight:800;cursor:pointer;font-family:Cairo,sans-serif;
                 min-width:160px;">
          <i class="fas fa-file-excel" style="margin-inline-end:8px;"></i>
          ${t('نعم — أنهِ وصدّر', 'YES — End & Export')}
        </button>
        <button id="logout-guard-no"
          style="background:rgba(255,255,255,0.06);color:var(--text-primary,#fff);
                 border:1px solid rgba(255,255,255,0.15);border-radius:10px;
                 padding:12px 24px;font-size:14px;font-weight:700;cursor:pointer;
                 font-family:Cairo,sans-serif;min-width:140px;">
          <i class="fas fa-arrow-left" style="margin-inline-end:8px;"></i>
          ${t('لا — ابق هنا', 'NO — Stay on Page')}
        </button>
      </div>
    </div>
  `;

  document.body.appendChild(modal);

  // YES handler: export → end session → logout
  document.getElementById('logout-guard-yes').addEventListener('click', async () => {
    const yesBtn = document.getElementById('logout-guard-yes');
    yesBtn.disabled = true;
    yesBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> ' + t('جاري التصدير...', 'Exporting...');
    try {
      await exportCurrentSession();          // trigger file download
      await new Promise(r => setTimeout(r, 800)); // brief wait for download to start
    } catch (e) {
      console.warn('Logout guard export failed:', e.message);
      // Continue with logout even if export fails
    }
    // End session on backend
    try {
      await apiFetch('/dashboard/sessions/end', { method: 'POST', body: JSON.stringify({}) });
    } catch (e) {
      console.warn('Logout guard session end failed:', e.message);
    }
    _performLogout();
  });

  // NO handler: just close modal, do nothing
  document.getElementById('logout-guard-no').addEventListener('click', () => {
    modal.remove();
  });
}

function updateUserCard(name, role) {
  const initials = name.split(' ').slice(0, 2).map(w => w[0]).join('');
  document.querySelector('.user-avatar').textContent = initials;
  document.querySelector('.user-info .name').textContent = name;
  const roleText = role === 'admin' ? t('مدير النظام', 'System Admin') : role === 'doctor' ? t('مشرف / دكتور', 'Supervisor / Doctor') : t('طالب', 'Student');
  document.querySelector('.user-info .role').textContent = roleText;
}

// ==========================================
// DASHBOARD DATA LOADING
// ==========================================
async function refreshCurrentUser() {
  try {
    const me = await apiFetch('/dashboard/me');
    CURRENT_USER = { id: me.id, name: me.name, role: me.role, email: me.email, subjects: me.subjects || [] };
    localStorage.setItem('mushref_user', JSON.stringify(CURRENT_USER));
    const topbarSubs = document.getElementById('topbar-subjects');
    if (topbarSubs && me.subjects && me.subjects.length > 0) {
      topbarSubs.textContent = t('المواد: ', 'Subjects: ') + me.subjects.join(t('، ', ', '));
    } else if (topbarSubs) {
      topbarSubs.textContent = '';
    }
  } catch (e) { console.warn('refreshCurrentUser', e.message); }
}

async function loadDashboardData() {
  await refreshCurrentUser();
  // Populate session subject dropdown from doctor's subjects
  populateSessionSubjects();
  await Promise.all([
    renderDoctorStats(),
    loadAbsentToday(),
    loadLiveAttendance(),
    loadStudents(),
    loadReportsData(),
    loadDoctorWarnings()
  ]);
  initCharts();
}

function populateSessionSubjects() {
  const select = document.getElementById('session-subject-select');
  if (!select || !CURRENT_USER) return;
  // CURRENT_USER.subjects is set by refreshCurrentUser (from /dashboard/me)
  const subjects = CURRENT_USER.subjects || [];

  // ── BUG #4 FIX: Only lock the dropdown when a session is actively running.
  // If no session → always keep it enabled so the doctor can change subject.
  if (!currentSessionId) {
    select.disabled = false;
  }
  // (When a session IS active, startSession() sets disabled=true — we leave it.)

  if (subjects.length === 0) {
    select.innerHTML = `<option value="">${t('لا توجد مواد', 'No subjects')}</option>`;
    return;
  }
  select.innerHTML = `<option value="">${t('اختر المادة', 'Select Subject')}</option>` +
    subjects.map(s => {
      const val = typeof s === 'string' ? s : s.name;
      const display = typeof s === 'string' ? s : s.display;
      return `<option value="${val}">${display}</option>`;
    }).join('');

  // ── BUG #4 FIX: Attach a one-time click guard so that even if the element
  // somehow ended up disabled without an active session, clicking it re-enables it.
  select.onclick = function () {
    if (!currentSessionId && this.disabled) {
      this.disabled = false;
    }
  };
}

async function loadStats() {
  try {
    const stats = await apiFetch('/dashboard/stats');
    updateStatCard(0, stats.total_students);
  } catch (e) {
    console.error('Failed to load stats:', e);
  }
  return renderDoctorStats();
}

let currentStatsFetch = 0;
async function renderDoctorStats(subjectName = null) {
  let fetchId = ++currentStatsFetch;
  try {
    const subject = subjectName || (document.getElementById('session-subject-select')?.value) || '';
    const query = subject ? `?subject=${encodeURIComponent(subject)}` : '';
    const stats = await apiFetch(`/dashboard/doctor/stats${query}`);
    if (fetchId !== currentStatsFetch) return; // Prevent race conditions

    // ── Box 1: إجمالي الطلاب ──────────────────────────────────────────────
    // Shows fixed enrolled count for the subject. "—" when no subject selected.
    const totalEl = document.getElementById('doctor-stat-total');
    if (totalEl) {
      totalEl.textContent = stats.enrolled_students != null
        ? stats.enrolled_students
        : '—';
    }

    // ── Box 2: الحضور الآن ─────────────────────────────────────────────────
    // Unique students who attended this calendar week (Mon–Fri).
    const liveEl = document.getElementById('doctor-stat-live');
    if (liveEl) liveEl.textContent = stats.weekly_present ?? 0;

    // ── Box 3: طلاب في خطر ───────────────────────────────────────────────
    const riskEl = document.getElementById('doctor-stat-risk');
    if (riskEl) riskEl.textContent = stats.at_risk_students ?? 0;
    if (riskEl) {
      const risk = Number(stats.at_risk_students ?? 0);
      riskEl.style.color = risk > 0 ? 'var(--accent-red)' : 'var(--accent-green)';
    }

    // Cache current academic week for manual-add payload
    if (stats.current_week) window._lastKnownWeekNumber = stats.current_week;

    // Mini stats inside live page (unchanged binding)
    const miniVals = document.querySelectorAll('#page-live .mini-stats .value');
    if (miniVals[0]) miniVals[0].textContent = stats.enrolled_students != null ? stats.enrolled_students : '—';
    if (miniVals[2]) miniVals[2].textContent = stats.at_risk_students ?? 0;
  } catch (e) { console.warn('renderDoctorStats', e.message); }
}

function updateStatCard(index, value) {
  const cards = document.querySelectorAll('#page-overview .stats-grid .stat-card .value');
  if (cards[index]) cards[index].textContent = value;
}

async function loadAiInsights() {
  try {
    const insights = await apiFetch('/dashboard/ai-insights');
    const container = document.getElementById('ai-insights-body');
    if (!container) return;
    if (!insights || insights.length === 0) {
      container.innerHTML = '<div style="text-align:center; padding:20px; color:var(--accent-green);"><i class="fas fa-check-circle" style="font-size:24px; display:block; margin-bottom:10px;"></i> لا توجد مخاطر غياب حالية للطلاب.</div>';
      return;
    }
    container.innerHTML = insights.map(ins => {
      const color = ins.level === 'critical' ? 'var(--accent-red)' : 'var(--accent-orange)';
      const bg = ins.level === 'critical' ? 'rgba(255,68,68,0.1)' : 'rgba(255,152,0,0.1)';
      const icon = ins.level === 'critical' ? 'fa-triangle-exclamation' : 'fa-circle-exclamation';
      return `
    <div style="display:flex; align-items:center; gap:12px; padding:12px; background:var(--bg-secondary); border-right: 3px solid ${color}; border-radius:8px;">
      <div style="width:40px; height:40px; border-radius:8px; display:flex; align-items:center; justify-content:center; background:${bg}; color:${color}; font-size:18px;">
        <i class="fas ${icon}"></i>
      </div>
      <div style="flex:1;">
        <div style="font-size:13px; color:var(--text-primary); margin-bottom:4px; line-height:1.5;">${ins.message}</div>
      </div>
      <div style="font-weight:900; font-size:14px; color:${color}; margin-left:10px; display:flex; flex-direction:column; align-items:center;">
        <span>${t('الاحتمالية', 'Probability')}</span>
        <span style="font-size:18px;">${ins.risk}%</span>
      </div>
    </div>
  `;
    }).join('');
  } catch (e) {
    const container = document.getElementById('ai-insights-body');
    if (container) container.innerHTML = `<div style="text-align:center; padding:20px; color:var(--accent-red);">${t('تعذر الاتصال بمحرك الذكاء الاصطناعي.', 'Could not connect to AI engine.')}</div>`;
  }
}

async function loadAbsentToday() {
  try {
    const subject = SELECTED_SUBJECT ||
      document.getElementById('session-subject-select')?.value || '';
    const qs = subject ? `?subject=${encodeURIComponent(subject)}` : '';
    const data = await apiFetch(`/dashboard/absent-today${qs}`); const students = data.students || [];
    const recentSubject = data.recent_subject || '';
    const allSubjects = data.subjects || [];
    const subjDropdown = document.getElementById('notify-subject');
    if (subjDropdown) {
      subjDropdown.innerHTML = `<option value="">${t('(بدون مادة محددة)', '(No specific subject)')}</option>` +
        allSubjects.map(s => `<option value="${s}" ${s === recentSubject ? 'selected' : ''}>${s}</option>`).join('');
    }
    updateNotifyMessage();
    const list = document.querySelector('#page-overview .absence-list');
    if (!list) return;
    if (students.length === 0) {
      list.innerHTML = `<div style="text-align:center;color:var(--accent-green);padding:20px;font-size:13px;"><i class="fas fa-circle-check" style="font-size:24px;margin-bottom:8px;display:block;"></i>${t('لا يوجد غائبون اليوم!', 'No absent students today!')}</div>`;
      return;
    }
    list.innerHTML = students.slice(0, 6).map(s => `
  <div class="absence-item">
    <span class="absence-name">${s.name}</span>
    <button class="badge-send" onclick="quickNotify(${s.id}, '${s.name.replace(/'/g, "\\'")}')">
      <i class="fas fa-paper-plane"></i> ${t('إرسال', 'Send')}
    </button>
  </div>
`).join('');
    const absentList = document.querySelector('.absent-students-list');
    if (absentList) {
      absentList.innerHTML = students.map(s => `
    <div class="absent-card" onclick="toggleAbsentCard(this)" data-id="${s.id}">
      <input type="checkbox" value="${s.id}">
      <span class="absent-count" style="color:var(--accent-red);">${s.total_absences || 0}</span>
      <span class="absent-name">${s.name}</span>
    </div>
  `).join('');
    }
  } catch (e) { console.warn('loadAbsentToday', e.message); }
}

async function loadLiveAttendance() {
  try {
    // ── Change #2A: pass current subject so backend filters to this week ──
    const subject = document.getElementById('session-subject-select')?.value || '';
    const qs = subject ? `?subject=${encodeURIComponent(subject)}` : '';
    const records = await apiFetch(`/dashboard/live-attendance${qs}`);
    const liveTbody = document.getElementById('live-tbody');
    const statusMap = { present: 'status-present', late: 'status-late', absent: 'status-absent', 'حضور_اداري': 'status-cyan' };
    const statusAr = { present: t('حاضر', 'Present'), late: t('متأخر', 'Late'), absent: t('غائب', 'Absent'), 'حضور_اداري': t('إداري', 'Admin') };
    const statusIcon = { present: 'fa-check', late: 'fa-clock', absent: 'fa-xmark', 'حضور_اداري': 'fa-stamp' };
    const rows = records.map(r => {
      return `
  <tr>
    <td style="display:flex; align-items:center; gap:10px;">
      <img src="${r.photo_url || '/static/default_avatar.png'}" style="width:36px; height:36px; border-radius:50%; object-fit:cover; border: 2px solid ${r.status === 'late' ? 'var(--accent-orange)' : 'var(--accent-green)'}">
      ${r.student_name}
    </td>
    <td>${r.subject}</td>
    <td>${r.time || '—'}</td>
    <td><span class="status-badge ${statusMap[r.status] || 'status-present'}">
      <i class="fas ${statusIcon[r.status] || 'fa-check'}"></i> ${statusAr[r.status] || r.status}
    </span></td>
  </tr>`;
    }).join('');
    if (liveTbody) liveTbody.innerHTML = rows || `<tr><td colspan="4" style="text-align:center;color:var(--text-muted);padding:20px;">${t('لا يوجد أي حضور مسجل هذا الأسبوع!', 'No attendance recorded this week!')}</td></tr>`;

    // Update live count badge
    const badge = document.getElementById('live-count-badge');
    if (badge) badge.textContent = records.length;
    // NOTE: Box 2 (doctor-stat-live) is now driven by renderDoctorStats() — NOT updated here.
  } catch (e) { console.warn('loadLiveAttendance', e.message); }
}

// (Removed manual add functions)

// ==========================================
// FIX #1: Update File button
// ==========================================
function _renderUpdateFileBadge() {
  const btn = document.getElementById('update-file-badge');
  if (!btn) return;
  // Show only if there's a previous export AND a session is currently active
  const shouldShow = _hasPreviousSessionExport && (currentSessionId !== null);
  btn.style.display = shouldShow ? 'flex' : 'none';
}

async function clickUpdateFileBadge() {
  try {
    await exportCurrentSession();
    await new Promise(r => setTimeout(r, 600));
  } catch (e) {
    console.warn('Update file export failed:', e.message);
  }
  // Reset the flag after updating
  _hasPreviousSessionExport = false;
  _renderUpdateFileBadge();
  showToast(t('تم تحديث الملف بنجاح', 'File updated successfully'), 'success');
}

async function loadReportsData() {
  try {
    const data = await apiFetch('/dashboard/reports');
    const subjFilter = document.getElementById('report-subject-filter');
    if (subjFilter && data.subjects) {
      subjFilter.innerHTML = `<option value="">${t('جميع المواد', 'All Subjects')}</option>` +
        data.subjects.map(s => `<option value="${s.replace(/"/g, '&quot;')}">${s}</option>`).join('');
    }
    const statsContainer = document.getElementById('reports-summary-stats');
    if (statsContainer && data.summary) {
      statsContainer.innerHTML = `
    <div class="stat-card stat-cyan" style="padding:14px 18px;"><div class="value" style="font-size:28px;">${data.summary.total_sessions}</div><div class="label">${t('إجمالي المحاضرات', 'Total Sessions')}</div></div>
    <div class="stat-card stat-red" style="padding:14px 18px;"><div class="value" style="font-size:28px;color:var(--accent-red);">${data.summary.absent_pct}%</div><div class="label">${t('نسبة الغياب', 'Absence Rate')}</div></div>
    <div class="stat-card stat-green" style="padding:14px 18px;"><div class="value" style="font-size:28px;">${data.summary.present_pct}%</div><div class="label">${t('نسبة الحضور', 'Attendance Rate')}</div></div>
    <div class="stat-card stat-purple" style="padding:14px 18px;"><div class="value" style="font-size:28px;">${data.summary.total_students}</div><div class="label">${t('إجمالي الطلاب', 'Total Students')}</div></div>
  `;
    }
    const tbody = document.getElementById('reports-tbody');
    if (tbody && data.students) {
      if (data.students.length === 0) {
        tbody.innerHTML = `<tr><td colspan="4" style="text-align:center;padding:20px;color:var(--text-muted);">${t('لا يوجد بيانات تقارير متاحة', 'No report data available')}</td></tr>`;
      } else {
        tbody.innerHTML = data.students.map(s => `
      <tr>
        <td><b>${s.name}</b></td>
        <td style="color:var(--accent-green);">${s.attended}</td>
        <td style="color:var(--accent-red);">${s.absent}</td>
        <td style="color:var(--accent-cyan);font-weight:700;">${s.rate}%</td>
      </tr>
    `).join('');
      }
    }
  } catch (e) { console.error('loadReportsData Error', e); }
}

async function loadScheduleData(role) {
  try {
    const endpoint = role === 'student' ? '/dashboard/student/schedule' : '/dashboard/schedule';
    const scheduleByDay = await apiFetch(endpoint);
    const daysOrder = ['السبت', 'الأحد', 'الإثنين', 'الثلاثاء', 'الأربعاء', 'الخميس'];
    const containerId = role === 'student' ? 'student-week-grid' : 'doctor-week-grid';
    const container = document.getElementById(containerId);
    if (!container) return;
    if (Object.keys(scheduleByDay).length === 0) {
      container.innerHTML = '<div style="text-align:center; padding:30px; color:var(--text-muted); width:100%;">لا توجد محاضرات في جدولك الحالي.</div>';
      return;
    }
    let html = '';
    for (const day of daysOrder) {
      if (!scheduleByDay[day] || scheduleByDay[day].length === 0) continue;
      html += `<div class="day-col"><div class="day-header">${day}</div>`;
      scheduleByDay[day].forEach(sess => {
        let attendanceRateHtml = '';
        if (role === 'doctor') {
          const rate = sess.attendance_rate || 0;
          const rateClass = rate >= 90 ? 'rate-high' : rate >= 70 ? 'rate-mid' : 'rate-low';
          attendanceRateHtml = `<span class="attend-rate ${rateClass}">${rate}% حضور</span>`;
        }
        html += `
      <div class="lecture-card" title="القاعة: ${sess.hall || 'غير محدد'} | الدكتور: ${sess.doctor || 'غير محدد'}">
        <div class="lecture-name">${sess.subject}</div>
        <div style="font-size:11px;color:var(--text-muted);margin-bottom:8px;">${sess.start || ''} - ${sess.end || ''} | ${sess.hall || ''}</div>
        ${attendanceRateHtml}
      </div>
    `;
      });
      html += `</div>`;
    }
    container.innerHTML = html;
  } catch (e) {
    console.error('loadScheduleData Error', e.message);
  }
}

async function loadStudents(search = '') {
  try {
    apiFetch('/dashboard/students/summary').then(sum => {
      const t = document.getElementById('stu-total');
      const a = document.getElementById('stu-active');
      const p = document.getElementById('stu-pct');
      const r = document.getElementById('stu-risk');
      if (t) t.textContent = sum.total;
      if (a) a.textContent = sum.active;
      if (p) p.textContent = sum.attendance_pct + '%';
      if (r) r.textContent = sum.at_risk;
    }).catch(() => { });
    const students = await apiFetch('/dashboard/students' + (search ? `?search=${encodeURIComponent(search)}` : ''));
    const tbody = document.getElementById('students-tbody');
    if (!tbody) return;
    if (students.length === 0) {
      tbody.innerHTML = '<tr><td colspan="3" style="text-align:center;color:var(--text-muted);padding:20px;">لا يوجد طلاب مطابقون</td></tr>';
      return;
    }
    tbody.innerHTML = students.map(s => {
      const attendancePct = Number(s.attendance_pct ?? 0);
      const isAtRisk = attendancePct < 75;
      const rateColor = attendancePct >= 85 ? 'var(--accent-green)' : attendancePct >= 75 ? 'var(--accent-orange)' : 'var(--accent-red)';
      const stuData = encodeURIComponent(JSON.stringify({ id: s.id, name: s.name, email: s.email, nfc_uid: s.nfc_uid }));
      return `<tr style="${isAtRisk ? 'background:rgba(255,68,68,0.10);' : ''}">
    <td style="display:flex; align-items:center; gap:10px;">
      <img src="${s.photo_url || '/static/default_avatar.png'}" style="width:36px; height:36px; border-radius:12px; object-fit:cover; border: 1px solid var(--border);">
      <b>${s.name}</b>
    </td>
    <td>
      <span style="color:${rateColor};font-weight:800;">${attendancePct.toFixed(1)}%</span>
      ${isAtRisk ? `<span class="status-badge status-absent" style="margin-inline-start:8px;">${t('في خطر', 'At Risk')}</span>` : ''}
    </td>
    <td>
      <button class="btn-action btn-secondary" style="padding:6px 10px;margin-left:6px;"
        onclick="sendWarningNotification(${s.id}, '${s.name.replace(/'/g, "\\'")}', '')">
        <i class="fas fa-triangle-exclamation"></i> ${t('إرسال إنذار', 'Send Warning')}
      </button>
      <button style="background:none;border:none;cursor:pointer;color:var(--accent-cyan);margin-left:8px;" title="تعديل"
        onclick="openStudentModal(JSON.parse(decodeURIComponent('${stuData}')))">
        <i class="fas fa-pen"></i>
      </button>
      <button style="background:none;border:none;cursor:pointer;color:var(--accent-red);" title="حذف"
        onclick="deleteStudent(${s.id}, '${s.name.replace(/'/g, "\\'")}')">
        <i class="fas fa-trash"></i>
      </button>
    </td>
  </tr>`;
    }).join('');
  } catch (e) { console.warn('loadStudents', e.message); }
}

async function loadStudentDashboard() {
  try {
    const data = await apiFetch('/dashboard/student/me');
    const { user, stats, subjects, log } = data;
    const photoUrl = user.photo_url || null;
    const initials = user.name.split(' ').slice(0, 2).map(w => w[0]).join('');
    document.querySelectorAll('.profile-avatar-lg, .student-sidebar .user-avatar, .profile-circle').forEach(el => {
      if (photoUrl) {
        el.innerHTML = `<img src="${photoUrl}" style="width:100%;height:100%;border-radius:50%;object-fit:cover;border:2px solid var(--accent-green);">`;
        el.style.background = 'none';
      } else {
        el.textContent = initials;
      }
    });
    document.querySelectorAll('.profile-info h2').forEach(el => el.textContent = user.name);
    const uidDisplay = document.getElementById('student-uid-display');
    if (uidDisplay) uidDisplay.textContent = user.nfc_uid || user.email;
    const profStats = document.querySelectorAll('.profile-stat .val');
    if (profStats[0]) {
      profStats[0].textContent = stats.attendance_rate + '%';
      profStats[0].style.color = stats.attendance_rate >= 85 ? 'var(--accent-green)' : 'var(--accent-orange)';
    }
    if (profStats[1]) profStats[1].textContent = stats.total_sessions - stats.attended;
    if (profStats[2]) profStats[2].textContent = subjects.length;
    const subjectsGrid = document.querySelector('.subjects-grid');
    if (subjectsGrid && subjects.length > 0) {
      subjectsGrid.innerHTML = '<div style="text-align:center;width:100%;padding:20px;"><i class="fas fa-spinner fa-spin"></i> جاري تحميل بيانات المواد...</div>';
      const cardsHtml = await Promise.all(subjects.map(async s => {
        let presentCount = 0;
        let absentCount = 0;
        try {
          const res = await apiFetch(`/dashboard/student/attendance?subject=${encodeURIComponent(s.subject)}`);
          if (res.records) {
            Object.values(res.records).forEach(week => {
              if (week.status === 'present') presentCount++;
              if (week.status === 'absent') absentCount++;
            });
          }
        } catch (e) { console.warn('Failed to load attendance for', s.subject); }

        const total = presentCount + absentCount;
        const rate = total > 0 ? Math.round((presentCount / total) * 100) : 0;
        const fillClass = rate >= 85 ? 'fill-green' : rate >= 70 ? 'fill-orange' : 'fill-red';
        const badgeClass = rate >= 75 ? 'badge-green' : rate >= 60 ? 'badge-yellow' : 'badge-red';
        return `<div class="subject-card" onclick="openSubjectWeeks('${s.subject.replace(/'/g, "\\'")}', ${presentCount}, ${total})" style="cursor:pointer;">
      <div class="subject-card-header">
        <div class="subject-name">${s.subject}</div>
        <span class="attendance-badge ${badgeClass}">${rate}%</span>
      </div>
      <div class="progress-bar"><div class="progress-fill ${fillClass}" style="width:${rate}%"></div></div>
      <div class="subject-detail"><span>حاضر: ${presentCount}</span><span>غائب: ${absentCount}</span></div>
    </div>`;
      }));
      subjectsGrid.innerHTML = cardsHtml.join('');
    }
    loadStudentWarnings();
    // إضافة حاوية الرسوم البيانية بعد المواد
    const chartsExisting = document.getElementById('attendance-charts');
    if (!chartsExisting) {
      const chartsDiv = document.createElement('div');
      chartsDiv.id = 'attendance-charts';
      chartsDiv.innerHTML = `
        <div class="charts-wrapper">
          <div class="chart-box">
            <div class="chart-title">${t('الحضور الأسبوعي', 'Weekly Attendance')}</div>
            <canvas id="weeklyBarChart"></canvas>
          </div>
          <div class="chart-box">
            <div class="chart-title">${t('الملخص الإجمالي', 'Overall Summary')}</div>
            <canvas id="weeklyPieChart"></canvas>
          </div>
        </div>
      `;
      const studentContent = document.querySelector('#student-page .student-content') || (subjectsGrid ? subjectsGrid.parentElement : null);
      if (studentContent) studentContent.appendChild(chartsDiv);
    }
    setTimeout(() => loadAttendanceCharts(), 0);
    const logList = document.querySelector('.log-list');
    if (logList && log.length > 0) {
      const statusMap = { present: 'status-present', late: 'status-late', absent: 'status-absent' };
      const statusAr = { present: 'حاضر', late: 'متأخر', absent: 'غائب' };
      const statusIcon = { present: 'fa-check', late: 'fa-clock', absent: 'fa-xmark' };
      logList.innerHTML = log.map(l => `
    <div class="log-item">
      <span class="log-date">${l.date || ''}</span>
      <span class="log-subject">${l.subject}</span>
      <span class="status-badge ${statusMap[l.status] || 'status-present'}">
        <i class="fas ${statusIcon[l.status] || 'fa-check'}"></i> ${statusAr[l.status] || l.status}
      </span>
    </div>
  `).join('');
    }
    const subjectsTable = document.querySelector('#page-s-subjects tbody');
    if (subjectsTable && subjects.length > 0) {
      subjectsTable.innerHTML = subjects.map(s => {
        const rate = s.total > 0 ? Math.round(s.attended / s.total * 100) : 0;
        const badgeClass = rate >= 85 ? 'status-present' : rate >= 70 ? 'status-late' : 'status-absent';
        return `<tr>
      <td><b>${s.subject}</b></td>
      <td style="color:var(--accent-green);">${s.attended}</td>
      <td style="color:var(--accent-red);">${s.total - s.attended}</td>
      <td><span class="status-badge ${badgeClass}">${rate}%</span></td>
    </tr>`;
      }).join('');
    }
    await loadScheduleData('student');
    document.querySelectorAll('.student-sidebar .user-avatar').forEach(el => el.textContent = initials);
    document.querySelectorAll('.student-sidebar .user-info .name').forEach(el => el.textContent = user.name);
  } catch (e) {
    showToast('تعذر تحميل بياناتك، تحقق من الاتصال', 'error');
  }
}

// ==========================================
// ATTENDANCE CHARTS (Student Dashboard)
// ==========================================
let weeklyBarChartInst = null;
let weeklyPieChartInst = null;

async function loadAttendanceCharts() {
  try {
    const res = await apiFetch('/dashboard/student/weekly-stats');
    const { weekly, totals } = res;

    const weeks = [];
    const presentData = [];
    const absentData = [];
    const cancelledData = [];
    for (let w = 1; w <= 14; w++) {
      weeks.push(t('أسبوع ', 'Week ') + w);
      const wk = weekly[String(w)] || { present: 0, absent: 0, cancelled: 0 };
      presentData.push(wk.present);
      absentData.push(wk.absent);
      cancelledData.push(wk.cancelled);
    }
    // --- Bar Chart (Stacked) ---i
    const barCtx = document.getElementById('weeklyBarChart');
    if (barCtx) {
      if (weeklyBarChartInst) weeklyBarChartInst.destroy();
      weeklyBarChartInst = new Chart(barCtx.getContext('2d'), {
        type: 'bar',
        data: {
          labels: weeks,
          datasets: [
            { label: t('حاضر', 'Present'), data: presentData, backgroundColor: '#22c55e' },
            { label: t('غائب', 'Absent'), data: absentData, backgroundColor: '#ef4444' },
            { label: 'إداري', data: weekAdmin, backgroundColor: '#f59e0b', borderRadius: 4 }
          ]
        },
        options: {
          responsive: true,
          plugins: { legend: { labels: { color: '#f0f4ff', font: { family: 'Cairo' } } } },
          scales: {
            x: { stacked: true, ticks: { color: '#8b99b8', font: { family: 'Cairo', size: 10 } }, grid: { color: 'rgba(255,255,255,0.05)' } },
            y: { stacked: true, beginAtZero: true, ticks: { color: '#8b99b8', stepSize: 1 }, grid: { color: 'rgba(255,255,255,0.05)' } }
          }
        }
      });
    }

    // --- Pie Chart ---
    const pieCtx = document.getElementById('weeklyPieChart');
    if (pieCtx) {
      if (weeklyPieChartInst) weeklyPieChartInst.destroy();
      weeklyPieChartInst = new Chart(pieCtx.getContext('2d'), {
        type: 'pie',
        data: {
          labels: [t('حاضر', 'Present'), t('غائب', 'Absent'), t('ملغي', 'Cancelled')],
          datasets: [{
            data: [totals.present, totals.absent, totals.cancelled],
            backgroundColor: ['#22c55e', '#ef4444', '#f97316'],
            borderColor: 'rgba(10,15,30,0.8)',
            borderWidth: 2
          }]
        },
        options: {
          responsive: true,
          plugins: { legend: { labels: { color: '#f0f4ff', font: { family: 'Cairo' } } } }
        }
      });
    }
  } catch (e) {
    console.warn('loadAttendanceCharts error:', e.message);
  }
}

// ==========================================
// WARNINGS SYSTEM
// ==========================================
async function loadStudentWarnings() {
  try {
    const res = await apiFetch('/dashboard/student/warnings');
    const warnings = res.warnings || [];
    let container = document.getElementById('student-warnings-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'student-warnings-container';
      const subjectsGrid = document.querySelector('.subjects-grid');
      if (subjectsGrid) subjectsGrid.parentElement.insertBefore(container, subjectsGrid);
    }
    if (warnings.length === 0) { container.innerHTML = ''; return; }
    container.innerHTML = warnings.map(w => `
            <div class="warning-banner">
                <i class="fas fa-triangle-exclamation"></i>
                <div>
                    <strong>تحذير غياب — ${w.subject}</strong>
                    <span>${w.consecutive_absences} غيابات متتالية (أسابيع ${w.weeks.join('، ')})</span>
                </div>
            </div>
        `).join('');
  } catch (e) { console.warn('loadStudentWarnings:', e.message); }
}

async function loadDoctorWarnings() {
  try {
    const res = await apiFetch('/dashboard/warnings');
    const warnings = res.warnings || [];
    let container = document.getElementById('doctor-warnings-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'doctor-warnings-container';
      const statsGrid = document.querySelector('#page-overview .stats-grid');
      if (statsGrid) statsGrid.parentElement.insertBefore(container, statsGrid.nextSibling);
    }
    if (warnings.length === 0) { container.innerHTML = ''; return; }
    container.innerHTML = `
            <div class="warnings-section">
                <div class="warnings-header">
                    <i class="fas fa-triangle-exclamation"></i>
                    <span>طلاب في خطر (${warnings.length})</span>
                </div>
                ${warnings.map(w => `
                    <div class="warning-item">
                        <span class="warning-name">${w.student_name}</span>
                        <span class="warning-subject">${w.subject}</span>
                        <span class="warning-count">${w.consecutive_absences} غيابات متتالية</span>
                        <button onclick="sendWarningNotification(${w.student_id}, '${w.student_name.replace(/'/g, "\\'")}', '${w.subject}')"
                            class="btn-warn-notify">
                            <i class="fas fa-paper-plane"></i> إشعار
                        </button>
                    </div>
                `).join('')}
            </div>
        `;
  } catch (e) { console.warn('loadDoctorWarnings:', e.message); }
}

async function sendWarningNotification(studentId, studentName, subject) {
  try {
    const subjectText = subject ? (' — ' + subject) : '';
    await apiFetch('/dashboard/notifications/send', {
      method: 'POST',
      body: JSON.stringify({
        student_ids: [studentId],
        subject: 'Attendance Warning' + subjectText,
        body: `Dear student ${studentName},\n\nYour attendance rate is below the required threshold. Please improve your attendance to avoid academic penalties.\n\nRegards,\nDoctor Dashboard`
      })
    });
    showToast(`تم إرسال تحذير لـ ${studentName} ✅`, 'success');
  } catch (e) { showToast('خطأ: ' + e.message, 'error'); }
}

// ==========================================
// STUDENT MANAGEMENT
// ==========================================
async function deleteStudent(id, name) {
  if (!confirm(`هل أنت متأكد من حذف الطالب "${name}"؟\nسيتم حذف سجلات حضوره أيضاً.`)) return;
  try {
    await apiFetch(`/dashboard/students/${id}`, { method: 'DELETE' });
    showToast(`✅ تم حذف "${name}" بنجاح`, 'success');
    loadStudents();
  } catch (e) { showToast('خطأ في الحذف: ' + e.message, 'error'); }
}

function openStudentModal(student = null) {
  document.getElementById('modal-student-id').value = student ? student.id : '';
  document.getElementById('modal-name').value = student ? student.name : '';
  document.getElementById('modal-email').value = student ? student.email : '';
  document.getElementById('modal-nfc').value = student ? (student.nfc_uid || '') : '';
  document.getElementById('modal-password').value = '';
  document.getElementById('modal-photo').value = '';
  document.getElementById('modal-title').textContent = student ? 'تعديل بيانات الطالب' : 'إضافة طالب جديد';
  document.getElementById('modal-password-row').style.display = student ? 'none' : 'block';
  document.getElementById('student-modal').style.display = 'flex';
}

function closeStudentModal() {
  document.getElementById('student-modal').style.display = 'none';
}

async function saveStudent() {
  const id = document.getElementById('modal-student-id').value;
  const name = document.getElementById('modal-name').value.trim();
  const email = document.getElementById('modal-email').value.trim();
  const nfc_uid = document.getElementById('modal-nfc').value.trim();
  const password = document.getElementById('modal-password').value.trim() || '123';
  const photoInput = document.getElementById('modal-photo');
  if (!name || !email) { showToast('الاسم والبريد مطلوبان', 'error'); return; }
  const btn = document.getElementById('modal-save-btn');
  btn.disabled = true; btn.textContent = 'جارٍ الحفظ...';
  const formData = new FormData();
  formData.append('name', name);
  formData.append('email', email);
  if (nfc_uid) formData.append('nfc_uid', nfc_uid);
  if (!id) formData.append('password', password);
  if (photoInput.files.length > 0) formData.append('photo', photoInput.files[0]);
  try {
    if (id) {
      await apiFetch(`/dashboard/students/${id}`, { method: 'PUT', body: formData });
      showToast('✅ تم تحديث بيانات الطالب', 'success');
    } else {
      await apiFetch('/dashboard/students', { method: 'POST', body: formData });
      showToast('✅ تم إضافة الطالب بنجاح', 'success');
    }
    closeStudentModal();
    loadStudents();
  } catch (e) {
    showToast('خطأ: ' + e.message, 'error');
  } finally {
    btn.disabled = false; btn.textContent = 'حفظ';
  }
}

// ==========================================
// EXPORT FUNCTIONS
// ==========================================
async function exportAttendance(sessionId = 1) {
  try {
    const res = await fetch(`${API}/export/attendance/${sessionId}`, { headers: { 'Authorization': `Bearer ${TOKEN}` } });
    if (!res.ok) throw new Error('فشل التصدير');
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url;
    a.download = `attendance_${sessionId}.xlsx`; a.click();
    URL.revokeObjectURL(url);
    showToast('تم تصدير الملف بنجاح ✅', 'success');
  } catch (e) { showToast('خطأ في التصدير: ' + e.message, 'error'); }
}

function exportReportsToPDF() {
  const element = document.getElementById('reports-table-container');
  if (!element) return;
  const opt = {
    margin: [10, 10, 10, 10],
    filename: 'تقرير_الحضور.pdf',
    image: { type: 'jpeg', quality: 0.98 },
    html2canvas: { scale: 2, useCORS: true },
    jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
  };
  const originalBg = element.style.backgroundColor;
  element.style.backgroundColor = '#ffffff';
  element.style.color = '#000000';
  document.querySelectorAll('#reports-table-container td').forEach(td => td.style.color = '#000');
  showToast('جاري تحضير ملف الـ PDF...', 'info');
  html2pdf().from(element).set(opt).save().then(() => {
    element.style.backgroundColor = originalBg;
    element.style.color = '';
    showToast('تم تحميل التقرير (PDF) بنجاح!', 'success');
  });
}

function exportReportsToExcel() {
  const table = document.querySelector('#reports-table-container table');
  if (!table) return;
  let csv = [];
  const rows = table.querySelectorAll('tr');
  for (let i = 0; i < rows.length; i++) {
    let row = [], cols = rows[i].querySelectorAll('td, th');
    for (let j = 0; j < cols.length; j++) row.push('"' + cols[j].innerText.replace(/"/g, '""') + '"');
    csv.push(row.join(','));
  }
  const csvStr = "\uFEFF" + csv.join('\n');
  const blob = new Blob([csvStr], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a'); a.href = url;
  a.download = 'تقرير_الحضور.csv'; a.click();
  URL.revokeObjectURL(url);
  showToast('تم تحميل التقرير (Excel/CSV) بنجاح!', 'success');
}

// ==========================================
// NOTIFICATION FUNCTIONS
// ==========================================
async function quickNotify(studentId, studentName) {
  const subject = "إشعار غياب - جامعة الزقازيق";
  const textArea = document.querySelector('.msg-body');
  let body = textArea ? textArea.value.replace('[اسم الطالب]', studentName) : `عزيزي الطالب/ة ${studentName}،\n\nنود إعلامك بتسجيل غيابك اليوم.\n\nمع تحيات،\nقسم نظام المعلومات`;
  try {
    await apiFetch('/dashboard/notifications/send', { method: 'POST', body: JSON.stringify({ student_ids: [studentId], subject, body }) });
    showToast(`تم إرسال إشعار لـ ${studentName} ✉️`, 'success');
  } catch (e) { showToast('خطأ: ' + e.message, 'error'); }
}

function toggleAbsentCard(card) {
  card.classList.toggle('selected');
  const cb = card.querySelector('input[type=checkbox]');
  if (cb) cb.checked = card.classList.contains('selected');
  const count = document.querySelectorAll('.absent-card.selected').length;
  const sendBtn = document.querySelector('#page-notifications .btn-primary');
  if (sendBtn) sendBtn.innerHTML = `<i class="fas fa-paper-plane"></i> إرسال إلى المحددين (${count})`;
}

function selectAll() {
  document.querySelectorAll('.absent-card').forEach(card => {
    card.classList.add('selected');
    const cb = card.querySelector('input[type=checkbox]');
    if (cb) cb.checked = true;
  });
  const count = document.querySelectorAll('.absent-card').length;
  const sendBtn = document.querySelector('#page-notifications .btn-primary');
  if (sendBtn) sendBtn.innerHTML = `<i class="fas fa-paper-plane"></i> إرسال إلى المحددين (${count})`;
}

function updateNotifyMessage() {
  const typeSelect = document.getElementById('notify-type');
  const subjSelect = document.getElementById('notify-subject');
  const textArea = document.querySelector('.msg-body');
  if (!typeSelect || !subjSelect || !textArea) return;
  const typeStr = typeSelect.value;
  const subjStr = subjSelect.value;
  if (subjStr) {
    textArea.value = `عزيزي الطالب/ة [اسم الطالب]،\n\nنود إعلامك بتسجيل غيابك اليوم في ${typeStr} مادة ${subjStr}.\nيرجى مراعاة الحضور المنتظم لتجنب الحرمان من دخول الامتحان.\n\nمع تحيات،\nقسم نظام المعلومات`;
  } else {
    textArea.value = `عزيزي الطالب/ة [اسم الطالب]،\n\nنود إعلامك بتسجيل غيابك اليوم.\nيرجى مراعاة الحضور المنتظم لتجنب الحرمان من دخول الامتحان.\n\nمع تحيات،\nقسم نظام المعلومات`;
  }
}

async function sendSelectedNotifications() {
  const selectedCards = document.querySelectorAll('.absent-card.selected');
  if (selectedCards.length === 0) { showToast('الرجاء تحديد طالب واحد على الأقل', 'warning'); return; }
  const studentIds = Array.from(selectedCards).map(card => parseInt(card.getAttribute('data-id')));
  const subject = document.querySelector('.msg-subject').value;
  const body = document.querySelector('.msg-body').value;
  const btn = document.querySelector('#page-notifications .btn-primary');
  const oldHtml = btn.innerHTML;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الإرسال...';
  btn.style.pointerEvents = 'none';
  try {
    const res = await apiFetch('/dashboard/notifications/send', { method: 'POST', body: JSON.stringify({ student_ids: studentIds, subject, body }) });
    showToast(res.message, 'success');
  } catch (e) { showToast(e.message, 'error'); }
  finally { btn.innerHTML = oldHtml; btn.style.pointerEvents = 'auto'; }
}

// ==========================================
// UI FUNCTIONS
// ==========================================
function showToast(msg, type = 'info') {
  let container = document.getElementById('toast-container');
  if (!container) {
    container = document.createElement('div');
    container.id = 'toast-container';
    container.style.cssText = 'position:fixed;top:20px;left:20px;z-index:9999;display:flex;flex-direction:column;gap:8px;';
    document.body.appendChild(container);
  }
  const colors = { success: '#00e676', error: '#ff4444', info: '#00d4ff', warning: '#ff9800' };
  const icons = { success: 'fa-circle-check', error: 'fa-circle-xmark', info: 'fa-circle-info', warning: 'fa-triangle-exclamation' };
  const toast = document.createElement('div');
  toast.style.cssText = `background:var(--bg-card);border:1px solid ${colors[type] || '#00d4ff'};border-radius:10px;padding:12px 18px;display:flex;align-items:center;gap:10px;font-family:'Cairo',sans-serif;font-size:13px;font-weight:600;color:var(--text-primary);box-shadow:0 4px 20px rgba(0,0,0,0.4);animation:slideInLeft 0.3s ease;min-width:240px;max-width:320px;`;
  toast.innerHTML = `<i class="fas ${icons[type] || 'fa-circle-info'}" style="color:${colors[type]};font-size:16px;"></i><span>${msg}</span>`;
  container.appendChild(toast);
  setTimeout(() => { toast.style.opacity = '0'; toast.style.transition = 'opacity 0.3s'; setTimeout(() => toast.remove(), 300); }, 3500);
}

const pageTitles = {
  overview: 'لوحة التحكم',
  students: 'إدارة الطلاب', grades: 'الدرجات',
  schedule: 'جدول المحاضرات',
  notifications: 'إشعارات الغياب', reports: 'التقارير',
  drive: 'مركز المواد الأكاديمية'
};

// ✅ FIXED: accept element parameter instead of using implicit event.currentTarget
function showPage(name, el) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  const page = document.getElementById('page-' + name);
  if (page) page.classList.add('active');
  document.querySelectorAll('.sidebar .nav-item').forEach(n => n.classList.remove('active'));
  if (el) el.classList.add('active');
  document.getElementById('page-title').textContent = pageTitles[name] || name;
  if (name === 'overview') { loadLiveAttendance(); renderDoctorStats(); }
  if (name === 'students') loadStudents();
  if (name === 'notifications') loadAbsentToday();
  if (name === 'schedule') loadSchedule();
  if (name === 'reports') loadReports();
  if (name === 'grades') loadGrades();
  if (name === 'drive') initDrive();
}



let currentChartFetch = 0;
let currentLineChartSubject = null;
async function initCharts() {
  if (!SELECTED_SUBJECT) return; // Prevent rendering chart without subject data

  let fetchId = ++currentChartFetch;
  let presentCount = 0, absentCount = 0, totalCount = 0;
  let weekLabels = ['الأسبوع 1', 'الأسبوع 2', 'الأسبوع 3', 'الأسبوع 4', 'الأسبوع 5'];
  let weekPresent = [0, 0, 0, 0, 0];
  let weekAbsent = [0, 0, 0, 0, 0];
  let weekAdmin = [0, 0, 0, 0, 0];

  try {
    const weeklyQuery = SELECTED_SUBJECT ? `?subject=${encodeURIComponent(SELECTED_SUBJECT)}` : '';
    const stats = await apiFetch(`/dashboard/doctor/stats${weeklyQuery}`);
    if (fetchId !== currentChartFetch) return; // Prevent race conditions

    if (stats.enrolled_students != null) {
      totalCount = stats.enrolled_students;
      presentCount = stats.weekly_present || 0;
      absentCount = Math.max(0, totalCount - presentCount);
    }

    console.log('=== CHART DEBUG ===');
    console.log('stats object:', JSON.stringify(stats));
    console.log('enrolled_students:', stats.enrolled_students);
    console.log('weekly_present:', stats.weekly_present);
    console.log('totalCount:', totalCount);
    console.log('presentCount:', presentCount);
    console.log('absentCount:', absentCount);

    // Update donut HTML elements
    const dPres = document.getElementById('donut-present-pct');
    const dAbs = document.getElementById('donut-absent-pct');
    if (dPres) dPres.textContent = totalCount ? presentCount : '—';
    if (dAbs) dAbs.textContent = totalCount ? absentCount : '—';

    const weekly = await apiFetch(`/dashboard/weekly${weeklyQuery}`);
    if (weekly.labels && weekly.labels.length > 0) {
      weekLabels = Array.from({ length: 14 }, (_, i) => t(`الأسبوع ${i + 1}`, `Week ${i + 1}`));
      weekPresent = weekly.present;
      weekAbsent = weekly.absent;
      weekAdmin = weekly.admin || new Array(14).fill(0);
    }
  } catch (e) { console.warn('Charts fetch failed', e.message); }

  const dCtx = document.getElementById('donutChart').getContext('2d');
  
  if (window.donutChartInstance) {
    // ✅ FIX BUG 3: Canvas Memory Leak - Update existing instance instead of destroying it
    window.donutChartInstance.data.datasets[0].data = [presentCount, absentCount];
    
    // Update the custom plugin's values (closure update)
    if (window.donutChartInstance.config.plugins && window.donutChartInstance.config.plugins[0]) {
      window.donutChartInstance.config.plugins[0].beforeDraw = function(chart) {
        const { ctx, chartArea } = chart;
        const centerX = (chartArea.left + chartArea.right) / 2;
        const centerY = (chartArea.top + chartArea.bottom) / 2;
        ctx.save();
        ctx.font = 'bold 28px Arial';
        ctx.fillStyle = '#ffffff';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(presentCount + ' / ' + totalCount, centerX, centerY);
        ctx.restore();
      };
    }
    
    window.donutChartInstance.update();
  } else {
    window.donutChartInstance = new Chart(dCtx, {
      type: 'doughnut',
      data: {
        datasets: [{
          data: [presentCount, absentCount],
          backgroundColor: ['#00e676', '#ff4444'],
          borderWidth: 0
        }]
      },
      options: { cutout: '72%', plugins: { legend: { display: false }, tooltip: { enabled: false } } },
      plugins: [{
        id: 'centerText',
        beforeDraw(chart) {
          const { ctx, chartArea } = chart;
          const centerX = (chartArea.left + chartArea.right) / 2;
          const centerY = (chartArea.top + chartArea.bottom) / 2;
          ctx.save();
          ctx.font = 'bold 28px Arial';
          ctx.fillStyle = '#ffffff';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'middle';
          ctx.fillText(presentCount + ' / ' + totalCount, centerX, centerY);
          ctx.restore();
        }
      }]
    });
  }

  const lCtx = document.getElementById('lineChart').getContext('2d');

  const subjectChanged = currentLineChartSubject !== SELECTED_SUBJECT;
  currentLineChartSubject = SELECTED_SUBJECT;

  if (lineChartInst && subjectChanged) {
    lineChartInst.destroy();
    lineChartInst = null;
  }

  if (!lineChartInst) {
    lineChartInst = new Chart(lCtx, {
      type: 'bar',
      data: {
        labels: weekLabels,
        datasets: [
          { label: t('حاضر', 'Present'), data: weekPresent, backgroundColor: '#00e676', borderRadius: 4 },
          { label: t('غائب', 'Absent'), data: weekAbsent, backgroundColor: '#ff4444', borderRadius: 4 },
          { label: t('إداري', 'Admin'), data: weekAdmin, backgroundColor: '#f59e0b', borderRadius: 4 }
        ]
      },
      options: {
        responsive: true,
        plugins: { legend: { labels: { color: '#8b949e', font: { family: 'Cairo', size: 12 }, boxWidth: 12 } } },
        scales: {
          x: { stacked: true, grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#8b949e', font: { family: 'Cairo' } } },
          y: {
            stacked: true,
            beginAtZero: true,
            max: totalCount,
            grid: { color: 'rgba(255,255,255,0.04)' },
            ticks: {
              stepSize: 1,
              precision: 0,
              color: '#8b949e',
              font: { family: 'Cairo' }
            }
          }
        }
      }
    });
  } else {
    // Only update data, NEVER clear history (no .destroy() or datasets=[])
    lineChartInst.data.labels = weekLabels;
    lineChartInst.data.datasets[0].data = weekPresent;
    lineChartInst.data.datasets[1].data = weekAbsent;
    lineChartInst.options.scales.y.max = totalCount;
    lineChartInst.update();
  }
}

// ==========================================
// SCHEDULE FUNCTIONS
// ==========================================
async function loadSchedule() {
  const container = document.querySelector('#page-schedule .week-grid');
  if (!container) return;
  container.innerHTML = '<div style="color:var(--text-muted);padding:40px;text-align:center;"><i class="fas fa-spinner fa-spin" style="font-size:24px;"></i></div>';
  try {
    const schedule = await apiFetch('/dashboard/schedule');
    const days = Object.keys(schedule);
    if (days.length === 0) {
      container.innerHTML = '<div style="color:var(--text-muted);padding:40px;text-align:center;">لا يوجد جدول مسجّل</div>';
      return;
    }
    container.style.gridTemplateColumns = `repeat(${days.length}, 1fr)`;
    container.innerHTML = days.map(day => {
      const lectures = schedule[day];
      return `<div class="day-col">
    <div class="day-header">${day}</div>
    ${lectures.map(lec => {
        const rate = lec.attendance_rate;
        const rateClass = rate >= 85 ? 'rate-high' : rate >= 70 ? 'rate-mid' : 'rate-low';
        const isSection = lec.subject.includes('سكشن');
        const groupLabel = isSection ? 'سكشن ' + lec.group : 'مجموعات ' + lec.group;
        const formattedSubject = lec.subject.replace(' (سكشن)', '') + ' (' + groupLabel + ')';
        return '<div class="lecture-card">' +
          '<div class="lecture-name">' + formattedSubject + '</div>' +
          '<div style="font-size:11px;color:var(--text-muted);margin-bottom:4px;">' + lec.start + ' - ' + lec.end + '</div>' +
          '<div style="font-size:11px;color:var(--text-muted);margin-bottom:6px;"><i class="fas fa-chalkboard-teacher" style="color:var(--accent-cyan);"></i> ' + lec.doctor + '</div>' +
          '<div style="display:flex;align-items:center;justify-content:space-between;">' +
          '<span style="font-size:11px;color:var(--text-muted);"><i class="fas fa-door-open"></i> ' + lec.hall + '</span>' +
          '<span class="attend-rate ' + rateClass + '">' + rate + '%</span>' +
          '</div></div>';
      }).join('')}
  </div>`;
    }).join('');
  } catch (e) {
    container.innerHTML = '<div style="color:var(--accent-red);padding:40px;text-align:center;">تعذّر تحميل الجدول</div>';
  }
}

async function loadStudentSchedule() {
  const container = document.querySelector('#page-s-schedule .week-grid');
  if (!container) return;
  try {
    const schedule = await apiFetch('/dashboard/student/schedule');
    const days = Object.keys(schedule);
    container.style.gridTemplateColumns = `repeat(${days.length}, 1fr)`;
    container.innerHTML = days.map(day => {
      const lectures = schedule[day];
      return `<div class="day-col">
    <div class="day-header">${day}</div>
    ${lectures.map(lec => {
        const isSection = lec.subject.includes('سكشن');
        const groupLabel = isSection ? 'سكشن ' + lec.group : 'مجموعات ' + lec.group;
        const formattedSubject = lec.subject.replace(' (سكشن)', '') + ' (' + groupLabel + ')';
        const rateClass = lec.attendance_rate >= 85 ? 'rate-high' : (lec.attendance_rate >= 70 ? 'rate-mid' : 'rate-low');
        return '<div class="lecture-card">' +
          '<div class="lecture-name">' + formattedSubject + '</div>' +
          '<div style="font-size:11px;color:var(--text-muted);margin-bottom:8px;">' + lec.start + ' - ' + lec.end + '</div>' +
          '<span class="attend-rate ' + rateClass + '">' + lec.attendance_rate + '%</span>' +
          '</div>';
      }).join('')}
  </div>`;
    }).join('');
  } catch (e) { console.warn('loadStudentSchedule', e.message); }
}

async function loadReports(from = '', to = '', subject = '') {
  try {
    let url = '/dashboard/reports';
    const params = [];
    if (from) params.push(`from=${from}`);
    if (to) params.push(`to=${to}`);
    if (subject) params.push(`subject=${encodeURIComponent(subject)}`);
    if (params.length) url += '?' + params.join('&');
    const data = await apiFetch(url);
    const { summary, students, subjects: subjectList } = data;
    const previewStats = document.querySelectorAll('#page-reports .preview-stats .value');
    if (previewStats[0]) previewStats[0].textContent = summary.total_sessions;
    if (previewStats[1]) previewStats[1].textContent = summary.absent_pct + '%';
    if (previewStats[2]) previewStats[2].textContent = summary.present_pct + '%';
    if (previewStats[3]) previewStats[3].textContent = summary.total_students;
    const tbody = document.querySelector('#page-reports .table-wrap tbody');
    if (tbody && students.length > 0) {
      tbody.innerHTML = students.map(s => {
        const rateColor = s.rate >= 85 ? 'var(--accent-cyan)' : s.rate >= 70 ? 'var(--accent-orange)' : 'var(--accent-red)';
        return `<tr>
      <td><b>${s.name}</b></td>
      <td style="color:var(--accent-green);">${s.attended}</td>
      <td style="color:var(--accent-red);">${s.absent}</td>
      <td style="color:${rateColor};font-weight:700;">${s.rate}%</td>
    </tr>`;
      }).join('');
    } else if (tbody) {
      tbody.innerHTML = '<tr><td colspan="4" style="text-align:center;color:var(--text-muted);padding:20px;">لا توجد بيانات</td></tr>';
    }
    const subjectSelect = document.querySelector('#page-reports select.filter-select');
    if (subjectSelect && subjectList.length > 0) {
      const current = subjectSelect.value;
      subjectSelect.innerHTML = '<option value="">جميع المواد</option>' +
        subjectList.map(s => `<option value="${s}" ${s === current ? 'selected' : ''}>${s}</option>`).join('');
    }
  } catch (e) { console.warn('loadReports', e.message); }
}

// ==========================================
// NFC FUNCTIONS
// ==========================================
async function handleNFCScan(uid) {
  const token = localStorage.getItem('mushref_token');
  if (!token) { showToast('يجب تسجيل الدخول أولاً', 'error'); playError(); return; }
  let sessionId = null;
  try {
    const sessionRes = await apiFetch('/dashboard/current-session');
    sessionId = sessionRes.session_id;
    if (!sessionId) { showToast('لا توجد جلسة مفتوحة الآن', 'error'); playError(); return; }
    const data = await apiFetch('/nfc/scan', {
      method: 'POST',
      body: JSON.stringify({ nfc_uid: uid, session_id: sessionId })
    });
    if (data.success) {
      showToast(data.message || 'تم تسجيل الحضور ✅', 'success');
      playSuccess();
      // عرض بطاقة آخر طالب مسجل
      showLastScanned(data.student_name, data.student_photo);

      // تحديث فوري للحضور المباشر + الغائبون + الإحصائيات (فقط عند النجاح)
      setTimeout(loadGateViolations, 300);
      await Promise.all([
        loadLiveAttendance(),
        loadAbsentToday(),
        loadStats()
      ]);
      initCharts();
    } else if (data.error === 'gate_not_passed') {
      showGateRejectionAlert();
      playError();
      const res = await apiFetch(`/gate/violations?session_id=${sessionId}`);
      const panel = document.getElementById('gate-violations-panel');
      const list = document.getElementById('gate-violations-list');
      if (panel && list) {
        if (!res || res.length === 0) {
          panel.style.display = 'none';
        } else {
          panel.style.display = 'block';
          list.innerHTML = res.map(v => `
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 6px 0; border-bottom: 1px solid rgba(251, 146, 60, 0.1);">
              <div style="display: flex; align-items: center; gap: 12px;">
                <div style="font-weight: bold; color: var(--text-primary);">${v.student_name}</div>
                <div style="color: var(--text-muted); font-size: 13px;">${v.attempt_time}</div>
              </div>
              <div style="background: var(--accent-orange); color: #000; padding: 2px 10px; border-radius: 12px; font-size: 11px; font-weight: bold;">
                ⚠ بدون بوابة
              </div>
            </div>
          `).join('');
        }
      }
    } else if (data.duplicate) {
      showToast(data.message || 'مسجل مسبقاً', 'warning');
      playDuplicate();
    } else {
      showToast(data.message || 'خطأ', 'error');
      playError();
    }
  } catch (e) {
    // Check if error is gate_not_passed from the catch block (if apiFetch throws for 403)
    if (e.message && e.message.includes('بوابة')) {
      showGateRejectionAlert();
      if (sessionId) {
        try {
          const res = await apiFetch(`/gate/violations?session_id=${sessionId}`);
          const panel = document.getElementById('gate-violations-panel');
          const list = document.getElementById('gate-violations-list');
          if (panel && list) {
            if (!res || res.length === 0) {
              panel.style.display = 'none';
            } else {
              panel.style.display = 'block';
              list.innerHTML = res.map(v => `
                <div style="display: flex; justify-content: space-between; align-items: center; padding: 6px 0; border-bottom: 1px solid rgba(251, 146, 60, 0.1);">
                  <div style="display: flex; align-items: center; gap: 12px;">
                    <div style="font-weight: bold; color: var(--text-primary);">${v.student_name}</div>
                    <div style="color: var(--text-muted); font-size: 13px;">${v.attempt_time}</div>
                  </div>
                  <div style="background: var(--accent-orange); color: #000; padding: 2px 10px; border-radius: 12px; font-size: 11px; font-weight: bold;">
                    ⚠ بدون بوابة
                  </div>
                </div>
              `).join('');
            }
          }
        } catch (err) {
          console.warn('Failed to load gate violations', err);
        }
      }
    } else {
      showToast(e.message || 'خطأ في تسجيل الحضور', 'error');
    }
    playError();
  }
}

function showGateRejectionAlert() {
  const alertDiv = document.createElement('div');
  alertDiv.innerHTML = `❌ لم يتم تسجيل حضورك — أنت لم تمر على بوابة الجامعة اليوم`;
  Object.assign(alertDiv.style, {
    position: 'fixed',
    top: '50%',
    left: '50%',
    transform: 'translate(-50%, -50%)',
    backgroundColor: '#dc2626',
    color: 'white',
    padding: '24px 32px',
    borderRadius: '12px',
    direction: 'rtl',
    fontSize: '20px',
    fontWeight: 'bold',
    boxShadow: '0 10px 25px rgba(0,0,0,0.5)',
    zIndex: '9999',
    textAlign: 'center'
  });
  document.body.appendChild(alertDiv);
  setTimeout(() => alertDiv.remove(), 800);
}

function showLastScanned(name, photoUrl) {
  const card = document.getElementById('last-scanned');
  if (!card || !name) return;
  const nameEl = document.getElementById('last-scanned-name');
  const photoEl = document.getElementById('last-scanned-photo');
  const timeEl = document.getElementById('last-scanned-time');
  if (nameEl) nameEl.textContent = name;
  if (photoEl) photoEl.src = photoUrl || '/static/default_avatar.png';
  if (timeEl) timeEl.textContent = new Date().toLocaleTimeString('ar-EG');
  card.style.display = 'flex';
  // إخفاء بعد 8 ثواني
  setTimeout(() => { card.style.display = 'none'; }, 8000);
}

async function loadGateViolations() {
  if (!currentSessionId) {
    const panel = document.getElementById('gate-violations-panel');
    if (panel) panel.style.display = 'none';
    return;
  }
  try {
    const res = await apiFetch(`/gate/violations?session_id=${currentSessionId}`);
    const panel = document.getElementById('gate-violations-panel');
    const list = document.getElementById('gate-violations-list');
    if (!panel || !list) return;

    if (!res || res.length === 0) {
      panel.style.display = 'none';
    } else {
      panel.style.display = 'block';
      list.innerHTML = res.map(v => `
        <div style="display: flex; justify-content: space-between; align-items: center; padding: 6px 0; border-bottom: 1px solid rgba(251, 146, 60, 0.1);">
          <div style="display: flex; align-items: center; gap: 12px;">
            <div style="font-weight: bold; color: var(--text-primary);">${v.student_name}</div>
            <div style="color: var(--text-muted); font-size: 13px;">${v.attempt_time}</div>
          </div>
          <div style="background: var(--accent-orange); color: #000; padding: 2px 10px; border-radius: 12px; font-size: 11px; font-weight: bold;">
            ⚠ بدون بوابة
          </div>
        </div>
      `).join('');
    }
  } catch (e) {
    console.warn('loadGateViolations error', e);
  }
}

// ==========================================
// LANGUAGE SYSTEM
// ==========================================
function setLanguage(lang) {
  localStorage.setItem('mushref_lang', lang);

  // Update all lang buttons (login page + dashboard page have different IDs)
  document.querySelectorAll('.lang-btn').forEach(btn => btn.classList.remove('active'));
  const loginBtn = document.getElementById(`lang-${lang}`);
  const docBtn = document.getElementById(`doc-lang-${lang}`);
  if (loginBtn) loginBtn.classList.add('active');
  if (docBtn) docBtn.classList.add('active');

  document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  document.documentElement.lang = lang;

  document.querySelectorAll('[data-ar][data-en]').forEach(el => {
    const val = lang === 'ar' ? el.getAttribute('data-ar') : el.getAttribute('data-en');

    // Handle input placeholders
    if (el.tagName === 'INPUT' && (el.type === 'text' || el.type === 'password' || el.type === 'search')) {
      const phAr = el.getAttribute('data-placeholder-ar');
      const phEn = el.getAttribute('data-placeholder-en');
      if (phAr || phEn) el.placeholder = lang === 'ar' ? (phAr || '') : (phEn || '');
      return;
    }

    // If element has a <span> child, set the span's text only (preserves <i> icons)
    const innerSpan = el.querySelector(':scope > span');
    if (innerSpan && !innerSpan.hasAttribute('data-ar')) {
      innerSpan.textContent = val;
      return;
    }

    // If element has NO child elements, safe to set textContent directly
    if (el.children.length === 0) {
      el.textContent = val;
      return;
    }

    // For elements with children but no inner span (e.g. chart labels with <b>),
    // find and update only the first text node
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null, false);
    const firstTextNode = walker.nextNode();
    if (firstTextNode) {
      firstTextNode.textContent = val;
    }
  });

  // Re-render dynamic content when language changes
  if (TOKEN && document.getElementById('dashboard-page') && document.getElementById('dashboard-page').style.display !== 'none') {
    loadLiveAttendance();
    loadAbsentToday();
    loadReportsData();
    populateSessionSubjects();
    if (CURRENT_USER) updateUserCard(CURRENT_USER.name, CURRENT_USER.role);
    refreshCurrentUser();
    const sessionStatusText = document.getElementById('session-status-text');
    if (sessionStatusText) {
      if (currentSessionId) {
        const subj = document.getElementById('session-subject-select')?.value || '';
        sessionStatusText.textContent = t('\u062c\u0644\u0633\u0629 \u0646\u0634\u0637\u0629 \u2014 ', 'Active Session \u2014 ') + subj;
      } else {
        sessionStatusText.textContent = t('\u0644\u0627 \u062a\u0648\u062c\u062f \u062c\u0644\u0633\u0629 \u0646\u0634\u0637\u0629', 'No Active Session');
      }
    }
  }
}

// ==========================================
// EVENT LISTENERS
// ==========================================
// ✅ NFC handler with gate control — ignores input when NFC reading is disabled
document.addEventListener('keypress', function (e) {
  // Ignore if focused on an input field
  const tag = document.activeElement?.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;

  if (nfcTimer) clearTimeout(nfcTimer);
  if (e.key === 'Enter') {
    if (nfcBuffer.length > 4) {
      if (!nfcReadingEnabled) {
        showToast(t('⚠️ قراءة NFC متوقفة — ابدأ الجلسة أولاً', '⚠️ NFC reading is paused — start a session first'), 'warning');
        playError();
      } else {
        handleNFCScan(nfcBuffer);
      }
    }
    nfcBuffer = '';
    return;
  }
  nfcBuffer += e.key;
  nfcTimer = setTimeout(() => { nfcBuffer = ''; }, 500);
});

let searchTimer = null;
document.addEventListener('DOMContentLoaded', () => {
  // Initialize language
  try {
    const savedLang = localStorage.getItem('mushref_lang') || 'ar';
    setLanguage(savedLang);
  } catch (e) {
    console.error('Error initializing language:', e);
  }

  // ✅ Req #1 & #2: Ensure all pages hidden, then show correct one
  // All three pages start with display:none in HTML
  document.getElementById('dashboard-page').style.display = 'none';
  document.getElementById('student-page').style.display = 'none';

  if (TOKEN && CURRENT_USER) {
    const savedRole = CURRENT_USER.role;
    const meEndpoint = savedRole === 'student' ? '/dashboard/student/me' : '/dashboard/me';

    apiFetch(meEndpoint).then(async (me) => {
      const role = savedRole === 'student' ? 'student' : (me.role || savedRole);
      CURRENT_USER = { name: me.name || me.user?.name, role: role, email: me.email || me.user?.email };
      localStorage.setItem('mushref_user', JSON.stringify(CURRENT_USER));
      document.getElementById('login-page').style.display = 'none';

      if (role === 'student') {
        document.getElementById('student-page').style.display = 'block';
        loadStudentDashboard();
      } else {
        document.getElementById('dashboard-page').style.display = 'block';
        updateUserCard(CURRENT_USER.name, role);
        await loadDashboardData();
        promptAttendanceSession();
      }
    }).catch(() => {
      TOKEN = null;
      CURRENT_USER = null;
      localStorage.removeItem('mushref_token');
      localStorage.removeItem('mushref_user');
      document.getElementById('login-page').style.display = 'flex';
    });
  } else {
    document.getElementById('login-page').style.display = 'flex';
  }

  // Search bar listener
  const searchBar = document.querySelector('.search-bar');
  if (searchBar) {
    searchBar.addEventListener('input', e => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => loadStudents(e.target.value), 400);
    });
  }

  // Enter key on password input
  const passwordInput = document.getElementById('password-input');
  if (passwordInput) {
    passwordInput.addEventListener('keypress', e => {
      if (e.key === 'Enter') doLogin();
    });
  }

  // Auto-refresh live attendance
  setInterval(() => {
    if (TOKEN && document.getElementById('dashboard-page').style.display !== 'none') {
      loadLiveAttendance();
    }
  }, 15000);

  // Error handling
  window.addEventListener('error', function (e) {
    if (e.message && e.message.includes('Cannot read properties of null')) {
      e.preventDefault();
    }
  }, true);
});

// ==========================================
// ✅ NFC SESSION CONTROL
// ==========================================

function onSubjectChange(subjectName) {
  if (subjectName) {
    // ✅ FIX BUG 1: Save selected value before reloading — loadDashboardData rebuilds the dropdown
    const savedSubject = subjectName;
    SELECTED_SUBJECT = savedSubject;
    loadDashboardData().then(() => {
      // Restore the selected value after dropdown is rebuilt
      const select = document.getElementById('session-subject-select');
      if (select) select.value = savedSubject;
    });
  }
}

function openAdminAttendanceModal() {
  if (!currentSessionId) {
    showToast('لا توجد جلسة نشطة', 'error');
    playError();
    return;
  }
  document.getElementById('admin-attendance-modal').style.display = 'flex';
  document.getElementById('admin-attendance-reason').value = 'Midterm';
  toggleAdminReasonInput();
}

function closeAdminAttendanceModal() {
  document.getElementById('admin-attendance-modal').style.display = 'none';
}

function toggleAdminReasonInput() {
  const select = document.getElementById('admin-attendance-reason');
  const customDiv = document.getElementById('admin-attendance-custom-reason');
  if (select.value === 'أخرى') {
    customDiv.style.display = 'block';
  } else {
    customDiv.style.display = 'none';
  }
}

async function submitAdminAttendance() {
  if (!currentSessionId) {
    showToast('لا توجد جلسة نشطة', 'error');
    return;
  }

  const select = document.getElementById('admin-attendance-reason');
  let reason = select.value;
  if (reason === 'أخرى') {
    const customInput = document.getElementById('admin-attendance-custom-input').value.trim();
    if (!customInput) {
      showToast('الرجاء كتابة السبب', 'warning');
      return;
    }
    reason = customInput;
  }

  if (!confirm('هل أنت متأكد من تسجيل حضور إداري للجميع؟ لا يمكن التراجع عن هذه الخطوة.')) {
    return;
  }

  try {
    const res = await apiFetch('/dashboard/sessions/admin-attendance', {
      method: 'POST',
      body: JSON.stringify({ session_id: currentSessionId, reason: reason })
    });
    if (res.success) {
      showToast('تم تسجيل الحضور الإداري بنجاح', 'success');
      playSuccess();
      closeAdminAttendanceModal();
      loadLiveAttendance();
    } else {
      showToast(res.message || 'خطأ', 'error');
    }
  } catch (e) {
    showToast('خطأ في الاتصال بالسيرفر', 'error');
  }
}


function openWarningModal() {
  const modal = document.getElementById('session-warning-modal');
  const modalSelect = document.getElementById('modal-subject-select');
  if (!modal || !modalSelect) return;

  const subjects = CURRENT_USER?.subjects || [];
  modalSelect.innerHTML = `<option value="">${t('اختر المادة', 'Select Subject')}</option>` +
    subjects.map(s => {
      const val = typeof s === 'string' ? s : s.name;
      const display = typeof s === 'string' ? s : s.display;
      return `<option value="${val}">${display}</option>`;
    }).join('');

  modal.style.display = 'flex';
}

function closeWarningModal() {
  const modal = document.getElementById('session-warning-modal');
  if (modal) modal.style.display = 'none';
}

function confirmWarningStart() {
  const modalSelect = document.getElementById('modal-subject-select');
  if (!modalSelect || !modalSelect.value) {
    showToast(t('يرجى اختيار مادة من القائمة', 'Please select a subject from the list'), 'warning');
    return;
  }

  // ✅ FIX BUG 2: Ensure main dropdown is populated, then set value and start session
  const mainSelect = document.getElementById('session-subject-select');
  if (mainSelect) {
    // Make sure the session dropdown has options (in case it wasn't populated)
    populateSessionSubjects();
    mainSelect.value = modalSelect.value;

    // If the option doesn't exist in the main dropdown, add it dynamically
    if (!mainSelect.value) {
      const opt = document.createElement('option');
      opt.value = modalSelect.value;
      opt.textContent = modalSelect.options[modalSelect.selectedIndex].textContent;
      mainSelect.appendChild(opt);
      mainSelect.value = modalSelect.value;
    }
  }

  closeWarningModal();
  // Call startSession directly — the subject is now set in the main dropdown
  startSession();
}

async function startSession() {
  // الحصول على المادة المختارة
  const subjectSelect = document.getElementById('session-subject-select');
  const subject = subjectSelect ? subjectSelect.value : '';
  if (!subject) {
    openWarningModal();
    return;
  }

  try {
    const res = await apiFetch('/dashboard/sessions/start', {
      method: 'POST',
      body: JSON.stringify({ subject })
    });

    if (!res.success) {
      showToast(res.message || t('خطأ في بدء الجلسة', 'Error starting session'), 'error');
      return;
    }

    currentSessionId = res.session_id;
    sessionStartTime = new Date();
    nfcReadingEnabled = true;

    // Evaluate update file badge visibility
    _renderUpdateFileBadge();

    document.getElementById('btn-start-session').style.display = 'none';
    document.getElementById('btn-stop-session').style.display = '';
    document.getElementById('session-timer').style.display = '';
    if (subjectSelect) subjectSelect.disabled = true;

    // BUG #1 defensive null-guard
    const statusDot = document.querySelector('#session-status i');
    if (statusDot) statusDot.style.color = 'var(--accent-green)';
    document.getElementById('session-status-text').textContent = t('جلسة نشطة — ', 'Active Session — ') + subject;
    sessionTimerInterval = setInterval(updateSessionTimer, 1000);
    gateViolationsInterval = setInterval(loadGateViolations, 30000);
    loadGateViolations(); // Initial load

    showToast(t('✅ تم بدء الجلسة — قراءة NFC مفعلة', '✅ Session started — NFC reading enabled'), 'success');
    playSuccess();
  } catch (e) {
    showToast(t('خطأ: ', 'Error: ') + (e.message || t('فشل بدء الجلسة', 'Failed to start session')), 'error');
  }
}

// ──────────────────────────────────────────────────────────────
// BUG #2 FIX: stopSession() now shows an export-confirm modal
// before doing anything. Neither YES nor NO path logs the doctor out.
//
// Flow:
//   1. Stop NFC + timer immediately (to prevent further scans).
//   2. Show modal: "هل تريد تصدير ملف الحضور؟"
//      YES → export Excel → end session on backend → reset UI
//      NO  → end session on backend → reset UI (no export)
//   3. In both cases: stay on the same page, no logout.
// ──────────────────────────────────────────────────────────────
async function stopSession() {
  // Capture session metadata BEFORE any teardown
  const sessionSubject = document.getElementById('session-subject-select')?.value || '—';
  const sessionDuration = sessionStartTime
    ? formatSessionDuration(Date.now() - sessionStartTime.getTime())
    : '00:00';
  const liveCount = document.getElementById('live-count-badge')?.textContent || '0';

  // ── Step 1: Stop NFC + timer immediately ──────────────────────
  nfcReadingEnabled = false;
  clearInterval(sessionTimerInterval);
  clearInterval(gateViolationsInterval);
  sessionTimerInterval = null;
  gateViolationsInterval = null;
  sessionStartTime = null;

  // ── Step 2: Show the export-confirm modal ─────────────────────
  _showSessionExportModal(sessionSubject, sessionDuration, liveCount);
}

// Internal helper — shown when the END button is pressed.
// Completely separate from the logout guard modal.
function _showSessionExportModal(sessionSubject, sessionDuration, liveCount) {
  // Remove any stale copy
  const existing = document.getElementById('session-export-confirm-modal');
  if (existing) existing.remove();

  const modal = document.createElement('div');
  modal.id = 'session-export-confirm-modal';
  modal.style.cssText = [
    'position:fixed', 'inset:0', 'z-index:99998',
    'background:rgba(0,0,0,0.72)',
    'display:flex', 'align-items:center', 'justify-content:center',
    'font-family:Cairo,sans-serif'
  ].join(';');

  modal.innerHTML = `
    <div style="background:var(--bg-card,#1a1f35);
                border:1px solid rgba(0,180,255,0.25);
                border-radius:18px;padding:36px 32px;
                max-width:420px;width:90%;text-align:center;
                box-shadow:0 20px 60px rgba(0,0,0,0.6);">
      <div style="font-size:42px;margin-bottom:12px;">📊</div>
      <h2 style="color:var(--text-primary,#fff);font-size:18px;font-weight:800;margin-bottom:10px;">
        ${t('هل تريد تصدير ملف الحضور؟', 'Export attendance file?')}
      </h2>
      <p style="color:var(--text-secondary,#8b99b8);font-size:13px;line-height:1.7;margin-bottom:8px;">
        ${t('المادة', 'Subject')}: <b style="color:var(--accent-cyan,#00d4ff);">${sessionSubject}</b>
        &nbsp;|&nbsp;
        ${t('المدة', 'Duration')}: <b style="color:var(--accent-cyan,#00d4ff);">${sessionDuration}</b>
      </p>
      <p style="color:var(--text-muted,#6b7b99);font-size:12px;margin-bottom:24px;">
        ${t('الطلاب الحاضرون', 'Present students')}: ${liveCount}
      </p>
      <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
        <button id="ses-export-yes"
          style="background:linear-gradient(135deg,#00d4ff,#0099cc);color:#000;
                 border:none;border-radius:10px;padding:12px 24px;
                 font-size:14px;font-weight:800;cursor:pointer;
                 font-family:Cairo,sans-serif;min-width:140px;">
          <i class="fas fa-file-excel" style="margin-inline-end:8px;"></i>
          ${t('نعم — صدّر', 'Yes — Export')}
        </button>
        <button id="ses-export-no"
          style="background:rgba(255,255,255,0.06);color:var(--text-primary,#fff);
                 border:1px solid rgba(255,255,255,0.15);border-radius:10px;
                 padding:12px 24px;font-size:14px;font-weight:700;cursor:pointer;
                 font-family:Cairo,sans-serif;min-width:140px;">
          <i class="fas fa-times" style="margin-inline-end:8px;"></i>
          ${t('لا — أنهِ فقط', 'No — End only')}
        </button>
      </div>
    </div>
  `;

  document.body.appendChild(modal);

  // ── YES: export → end session → reset UI ──────────────────────
  document.getElementById('ses-export-yes').addEventListener('click', async () => {
    const btn = document.getElementById('ses-export-yes');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> ' +
      t('جاري التصدير...', 'Exporting...');
    try {
      await exportCurrentSession();
      _hasPreviousSessionExport = true; // Mark that we exported
      await new Promise(r => setTimeout(r, 700)); // let download initiate
    } catch (e) {
      console.warn('Session export failed:', e.message);
      showToast(t('فشل التصدير — سيتم إنهاء الجلسة', 'Export failed — ending session anyway'), 'warning');
    }
    modal.remove();
    await _finalizeSessionEnd(sessionSubject, liveCount, sessionDuration);
  });

  // ── NO: end session without exporting ─────────────────────────
  document.getElementById('ses-export-no').addEventListener('click', async () => {
    modal.remove();
    await _finalizeSessionEnd(sessionSubject, liveCount, sessionDuration);
  });
}

// Shared teardown called after the export choice is made.
async function _finalizeSessionEnd(sessionSubject, liveCount, sessionDuration) {
  // Reset UI to stopped state
  document.getElementById('btn-start-session').style.display = '';
  document.getElementById('btn-stop-session').style.display = 'none';
  const nfcToggleBtn = document.getElementById('btn-nfc-toggle');
  if (nfcToggleBtn) nfcToggleBtn.style.display = 'none';
  document.getElementById('session-timer').style.display = 'none';

  const subjectSelect = document.getElementById('session-subject-select');
  if (subjectSelect) subjectSelect.disabled = false;

  const statusDot = document.querySelector('#session-status i');
  if (statusDot) statusDot.style.color = 'var(--accent-red)';
  const statusText = document.getElementById('session-status-text');
  if (statusText) statusText.textContent = t('لا توجد جلسة نشطة', 'No Active Session');

  // End session on backend
  try {
    const endRes = await apiFetch('/dashboard/sessions/end', {
      method: 'POST',
      body: JSON.stringify({})
    });
    const warningsCount = Array.isArray(endRes.warnings) ? endRes.warnings.length : 0;
    if (warningsCount > 0) {
      showToast(
        `${warningsCount} ${t('طالب في خطر بعد إنهاء الجلسة', 'students are at risk after ending session')}`,
        'warning'
      );
    }
  } catch (e) {
    console.warn('_finalizeSessionEnd backend call failed:', e.message);
  }

  currentSessionId = null;

  // Refresh dashboard data in background
  loadStats();
  loadLiveAttendance();
}

function formatSessionDuration(ms) {
  const totalSec = Math.floor(ms / 1000);
  const h = Math.floor(totalSec / 3600);
  const m = Math.floor((totalSec % 3600) / 60);
  const s = totalSec % 60;
  if (h > 0) return `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

async function exportSessionPDF() {
  try {
    // Capture the overview page as PDF using html2pdf
    const element = document.getElementById('page-overview');
    if (!element) { showToast('لا يمكن تصدير التقرير', 'error'); return; }
    showToast('جاري تحضير التقرير...', 'info');
    const opt = {
      margin: [10, 10, 10, 10],
      filename: `تقرير_الجلسة_${new Date().toLocaleDateString('ar-EG')}.pdf`,
      image: { type: 'jpeg', quality: 0.95 },
      html2canvas: { scale: 2, useCORS: true, backgroundColor: '#0a0f1e' },
      jsPDF: { unit: 'mm', format: 'a4', orientation: 'landscape' }
    };
    await html2pdf().set(opt).from(element).save();
    showToast('تم تصدير التقرير بنجاح ✅', 'success');
  } catch (e) {
    showToast('خطأ في تصدير PDF: ' + e.message, 'error');
  }
}


function updateSessionTimer() {
  if (!sessionStartTime) return;
  const diff = Math.floor((Date.now() - sessionStartTime.getTime()) / 1000);
  const h = String(Math.floor(diff / 3600)).padStart(2, '0');
  const m = String(Math.floor((diff % 3600) / 60)).padStart(2, '0');
  const s = String(diff % 60).padStart(2, '0');
  document.getElementById('session-timer').textContent = `${h}:${m}:${s}`;
}

async function exportCurrentSession() {
  try {
    const token = localStorage.getItem('mushref_token') || TOKEN;
    const res = await fetch(`${API}/export/current`, {
      headers: { 'Authorization': `Bearer ${token}` }
    });
    if (!res.ok) {
      const data = await res.json().catch(() => ({}));
      throw new Error(data.message || 'فشل التصدير');
    }
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url;
    const contentDisposition = res.headers.get('content-disposition');
    let filename = 'حضور.xlsx';
    if (contentDisposition) {
      const match = contentDisposition.match(/filename\*?=(?:UTF-8''|"?)([^"\s;]+)/i);
      if (match) filename = decodeURIComponent(match[1]);
    }
    a.download = filename; a.click();
    URL.revokeObjectURL(url);
    showToast('تم تصدير ملف Excel بنجاح ✅', 'success');
  } catch (e) { showToast('خطأ في التصدير: ' + e.message, 'error'); }
}

// ==========================================
// ✅ DOCTOR PROFILE
// ==========================================
function openDoctorProfile() {
  const modal = document.getElementById('doctor-profile-modal');
  modal.style.display = 'flex';

  const nameEl = document.getElementById('profile-name');
  const emailEl = document.getElementById('profile-email');
  const subsEl = document.getElementById('profile-subjects');
  const photoEl = document.getElementById('profile-photo-preview');

  if (CURRENT_USER) {
    nameEl.textContent = CURRENT_USER.name || '—';
    emailEl.textContent = CURRENT_USER.email || '—';
  }

  // Fetch fresh data
  apiFetch('/dashboard/me').then(me => {
    nameEl.textContent = me.name;
    emailEl.textContent = me.email;
    subsEl.textContent = (me.subjects || []).join('، ') || 'لا توجد مواد';
    if (me.photo_url) {
      photoEl.innerHTML = `<img src="${me.photo_url}" style="width:100%;height:100%;object-fit:cover;border-radius:50%;">`;
    } else {
      const initials = me.name.split(' ').slice(0, 2).map(w => w[0]).join('');
      photoEl.textContent = initials;
    }
  }).catch(() => { });
}

function closeDoctorProfile() {
  document.getElementById('doctor-profile-modal').style.display = 'none';
}

async function uploadDoctorPhoto(input) {
  if (!input.files.length) return;
  const formData = new FormData();
  formData.append('photo', input.files[0]);
  try {
    await apiFetch('/dashboard/me', { method: 'PUT', body: formData });
    showToast('✅ تم تحديث الصورة', 'success');
    openDoctorProfile(); // refresh
  } catch (e) {
    showToast('خطأ: ' + e.message, 'error');
  }
}

// ==========================================
// ✅ GRADES FUNCTIONS
// ==========================================
let currentGradesSubject = '';

async function loadGrades(subject = '') {
  const tbody = document.getElementById('grades-tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;padding:30px;color:var(--text-muted);"><i class="fas fa-spinner fa-spin"></i></td></tr>';
  try {
    const url = '/dashboard/grades' + (subject ? `?subject=${encodeURIComponent(subject)}` : '');
    const data = await apiFetch(url);
    const students = data.students || [];
    const subjects = data.subjects || [];
    currentGradesSubject = data.current_subject || '';

    // Populate subject filter dropdown
    const subjectFilter = document.getElementById('grades-subject-filter');
    if (subjectFilter && subjects.length > 0) {
      subjectFilter.innerHTML = subjects.map(s =>
        `<option value="${s}" ${s === currentGradesSubject ? 'selected' : ''}>${s}</option>`
      ).join('');
    }

    if (students.length === 0) {
      tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;padding:20px;color:var(--text-muted);">لا يوجد طلاب</td></tr>';
      return;
    }
    tbody.innerHTML = students.map(s => {
      const midVal = s.midterm != null ? s.midterm : '';
      const q1Val = s.quiz1 != null ? s.quiz1 : '';
      const q2Val = s.quiz2 != null ? s.quiz2 : '';
      const pracVal = s.practical != null ? s.practical : '';
      const finalVal = s.final_exam != null ? s.final_exam : '';
      const totalVal = s.total != null ? s.total : '—';
      return `
      <tr data-student-id="${s.id}">
        <td><b>${s.name}</b></td>
        <td><input type="number" class="grade-input" id="g-mid-${s.id}" min="0" max="100" placeholder="—" value="${midVal}" onchange="calcTotal(${s.id})"></td>
        <td><input type="number" class="grade-input" id="g-q1-${s.id}" min="0" max="100" placeholder="—" value="${q1Val}" onchange="calcTotal(${s.id})"></td>
        <td><input type="number" class="grade-input" id="g-q2-${s.id}" min="0" max="100" placeholder="—" value="${q2Val}" onchange="calcTotal(${s.id})"></td>
        <td><input type="number" class="grade-input" id="g-prac-${s.id}" min="0" max="100" placeholder="—" value="${pracVal}" onchange="calcTotal(${s.id})"></td>
        <td><input type="number" class="grade-input" id="g-final-${s.id}" min="0" max="100" placeholder="—" value="${finalVal}" onchange="calcTotal(${s.id})"></td>
        <td><span class="grade-total" id="g-total-${s.id}">${totalVal}</span></td>
        <td><button class="btn-action btn-primary" style="padding:4px 12px;font-size:12px;" onclick="saveGrade(${s.id})"><i class="fas fa-save"></i></button></td>
      </tr>
    `;
    }).join('');
  } catch (e) {
    tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;padding:20px;color:var(--accent-red);">خطأ في تحميل الدرجات</td></tr>';
    console.error('loadGrades error:', e);
  }
}

function calcTotal(studentId) {
  const mid = parseFloat(document.getElementById(`g-mid-${studentId}`)?.value) || 0;
  const q1 = parseFloat(document.getElementById(`g-q1-${studentId}`)?.value) || 0;
  const q2 = parseFloat(document.getElementById(`g-q2-${studentId}`)?.value) || 0;
  const prac = parseFloat(document.getElementById(`g-prac-${studentId}`)?.value) || 0;
  const final_ = parseFloat(document.getElementById(`g-final-${studentId}`)?.value) || 0;
  const total = mid + q1 + q2 + prac + final_;
  const el = document.getElementById(`g-total-${studentId}`);
  if (el) {
    el.textContent = total;
    el.style.color = total >= 50 ? 'var(--accent-green)' : 'var(--accent-red)';
  }
}

async function saveGrade(studentId) {
  if (!currentGradesSubject) {
    showToast('يجب اختيار المادة أولاً', 'warning');
    return;
  }

  const midterm = parseFloat(document.getElementById(`g-mid-${studentId}`)?.value) || null;
  const quiz1 = parseFloat(document.getElementById(`g-q1-${studentId}`)?.value) || null;
  const quiz2 = parseFloat(document.getElementById(`g-q2-${studentId}`)?.value) || null;
  const practical = parseFloat(document.getElementById(`g-prac-${studentId}`)?.value) || null;
  const final_exam = parseFloat(document.getElementById(`g-final-${studentId}`)?.value) || null;

  try {
    const res = await apiFetch('/dashboard/grades', {
      method: 'POST',
      body: JSON.stringify({
        student_id: studentId,
        subject_name: currentGradesSubject,
        midterm, quiz1, quiz2, practical, final_exam
      })
    });
    showToast(res.message || '✅ تم حفظ الدرجات', 'success');
    // Update total from server
    const totalEl = document.getElementById(`g-total-${studentId}`);
    if (totalEl && res.total != null) {
      totalEl.textContent = res.total;
      totalEl.style.color = res.total >= 50 ? 'var(--accent-green)' : 'var(--accent-red)';
    }
  } catch (e) {
    showToast('خطأ في حفظ الدرجات: ' + e.message, 'error');
  }
}

async function saveAllGrades() {
  if (!currentGradesSubject) {
    showToast('يجب اختيار المادة أولاً', 'warning');
    return;
  }

  const rows = document.querySelectorAll('#grades-tbody tr[data-student-id]');
  const grades = [];
  rows.forEach(row => {
    const sid = row.getAttribute('data-student-id');
    const midterm = parseFloat(document.getElementById(`g-mid-${sid}`)?.value) || null;
    const quiz1 = parseFloat(document.getElementById(`g-q1-${sid}`)?.value) || null;
    const quiz2 = parseFloat(document.getElementById(`g-q2-${sid}`)?.value) || null;
    const practical = parseFloat(document.getElementById(`g-prac-${sid}`)?.value) || null;
    const final_exam = parseFloat(document.getElementById(`g-final-${sid}`)?.value) || null;
    if (midterm != null || quiz1 != null || quiz2 != null || practical != null || final_exam != null) {
      grades.push({ student_id: parseInt(sid), midterm, quiz1, quiz2, practical, final_exam });
    }
  });

  if (grades.length === 0) {
    showToast('لا توجد درجات لحفظها', 'warning');
    return;
  }

  try {
    const res = await apiFetch('/dashboard/grades/batch', {
      method: 'POST',
      body: JSON.stringify({ subject_name: currentGradesSubject, grades })
    });
    showToast(res.message || '✅ تم حفظ جميع الدرجات', 'success');
    loadGrades(currentGradesSubject); // Refresh
  } catch (e) {
    showToast('خطأ: ' + e.message, 'error');
  }
}

async function loadStudentGrades() {
  const tbody = document.getElementById('student-grades-tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:30px;color:var(--text-muted);"><i class="fas fa-spinner fa-spin"></i> جاري تحميل الدرجات...</td></tr>';
  try {
    const data = await apiFetch('/dashboard/student/grades');
    const grades = data.grades || [];
    if (grades.length === 0) {
      tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:30px;color:var(--text-muted);"><i class="fas fa-graduation-cap" style="font-size:24px;margin-bottom:8px;display:block;opacity:0.4;"></i>لم يتم إدخال درجات بعد</td></tr>';
      return;
    }
    tbody.innerHTML = grades.map(g => {
      const totalColor = g.total != null && g.total >= 50 ? 'var(--accent-green)' : 'var(--accent-red)';
      return `<tr>
        <td><b>${g.subject}</b></td>
        <td>${g.midterm != null ? g.midterm : '—'}</td>
        <td>${g.quiz1 != null ? g.quiz1 : '—'}</td>
        <td>${g.quiz2 != null ? g.quiz2 : '—'}</td>
        <td>${g.practical != null ? g.practical : '—'}</td>
        <td>${g.final_exam != null ? g.final_exam : '—'}</td>
        <td style="font-weight:700;color:${totalColor};">${g.total != null ? g.total : '—'}</td>
      </tr>`;
    }).join('');
  } catch (e) {
    tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:20px;color:var(--accent-red);">خطأ في تحميل الدرجات</td></tr>';
    console.error('loadStudentGrades error:', e);
  }
}
// ==========================================
// Subject 14-Week Detail View
// ==========================================
async function openSubjectWeeks(subjectName, attended, total) {
  const rate = total > 0 ? Math.round(attended / total * 100) : 0;
  const rateColor = rate >= 85 ? 'var(--accent-green)' : rate >= 70 ? 'var(--accent-orange)' : 'var(--accent-red)';

  // جيب attendance data
  let records = {};
  try {
    const token = localStorage.getItem('mushref_token');
    const res = await fetch(`/dashboard/student/attendance?subject=${encodeURIComponent(subjectName)}`, {
      headers: { Authorization: 'Bearer ' + token }
    });
    if (res.ok) {
      const data = await res.json();
      const me = await apiFetch('/dashboard/student/me');
      const studentId = me?.user?.id || me?.id;
      records = data?.records || {};
    }
  } catch (e) { }

  // ابني الـ 14 boxes
  let weeksHtml = '';
  // جيب أكبر أسبوع موجود في البيانات
  const maxWeek = Math.max(14, ...Object.keys(records).map(Number));
  for (let w = 1; w <= maxWeek; w++) {
    const weekData = records[w] || records[String(w)];
    const status = weekData?.status || 'empty';
    const map = {
      present: { cls: 'week-present', label: 'حاضر' },
      absent: { cls: 'week-absent', label: 'غائب' },
      cancelled: { cls: 'week-cancelled', label: 'ملغاة' },
      'حضور_اداري': { cls: 'week-admin', label: 'إداري' },
      empty: { cls: 'week-empty', label: 'لم يُسجل' }
    };
    const { cls, label } = map[status] || map.empty;
    weeksHtml += `
      <div class="week-box ${cls}" title="أسبوع ${w} — ${label}">
        <span class="week-num">${w}</span>
        <span class="week-label">${label}</span>
      </div>`;
  }

  // عرض modal
  let modal = document.getElementById('subject-weeks-modal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'subject-weeks-modal';
    modal.style.cssText = `
      position:fixed;inset:0;background:rgba(0,0,0,0.7);z-index:9999;
      display:flex;align-items:center;justify-content:center;padding:20px;`;
    modal.onclick = (e) => { if (e.target === modal) modal.remove(); };
    document.body.appendChild(modal);
  }

  modal.innerHTML = `
    <div style="background:var(--bg-primary);border-radius:16px;padding:28px;max-width:700px;width:100%;max-height:85vh;overflow-y:auto;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
        <h2 style="font-size:18px;font-weight:800;color:var(--text-primary);">${subjectName}</h2>
        <button onclick="document.getElementById('subject-weeks-modal').remove()"
          style="background:none;border:none;color:var(--text-muted);font-size:22px;cursor:pointer;">✕</button>
      </div>
      <div style="display:flex;gap:16px;margin-bottom:24px;flex-wrap:wrap;">
        <div style="background:var(--bg-secondary);border-radius:10px;padding:12px 20px;text-align:center;">
          <div style="font-size:22px;font-weight:800;color:${rateColor};">${rate}%</div>
          <div style="font-size:12px;color:var(--text-muted);">نسبة الحضور</div>
        </div>
        <div style="background:var(--bg-secondary);border-radius:10px;padding:12px 20px;text-align:center;">
          <div style="font-size:22px;font-weight:800;color:var(--accent-green);">${attended}</div>
          <div style="font-size:12px;color:var(--text-muted);">حاضر</div>
        </div>
        <div style="background:var(--bg-secondary);border-radius:10px;padding:12px 20px;text-align:center;">
          <div style="font-size:22px;font-weight:800;color:var(--accent-red);">${total - attended}</div>
          <div style="font-size:12px;color:var(--text-muted);">غائب</div>
        </div>
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px;">
        <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:var(--text-muted);">
          <span style="width:12px;height:12px;border-radius:50%;background:var(--accent-green);display:inline-block;"></span>حاضر</span>
        <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:var(--text-muted);">
          <span style="width:12px;height:12px;border-radius:50%;background:var(--accent-red);display:inline-block;"></span>غائب</span>
        <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:var(--text-muted);">
          <span style="width:12px;height:12px;border-radius:50%;background:var(--accent-orange);display:inline-block;"></span>ملغاة</span>
        <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:var(--text-muted);">
          <span style="width:12px;height:12px;border-radius:50%;background:var(--accent-cyan);display:inline-block;"></span>إداري</span>
        <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:var(--text-muted);">
          <span style="width:12px;height:12px;border-radius:50%;background:var(--bg-secondary);border:1px solid var(--border-color);display:inline-block;"></span>لم يُسجل</span>
      </div>
      <div class="tracker-weeks-grid">${weeksHtml}</div>
    </div>`;
}

function renderSubjectMaterialsSection(subjectName) {
  const materialsSection = document.querySelector('#subject-materials-section .card-body');
  if (!materialsSection) return;

  const materials = [];
  const iconByType = {
    pdf: 'fa-file-pdf',
    word: 'fa-file-word',
    video: 'fa-file-video'
  };

  let cardsHtml = '';
  if (materials.length > 0) {
    cardsHtml = materials.map(material => `
      <div class="subject-material-card">
        <div class="subject-material-icon"><i class="fas ${iconByType[material.type] || 'fa-file'}"></i></div>
        <div class="subject-material-name">${material.name || subjectName}</div>
        <div class="subject-material-date">${material.uploaded_at || '—'}</div>
        <div class="subject-material-date">Doctor: ${material.doctor || 'Doctor'}</div>
      </div>
    `).join('');
  } else {
    const previewMaterials = [
      { type: 'pdf', name: `${subjectName} - Lecture Notes`, uploaded_at: '2026-04-01', doctor: 'Doctor Ahmed' },
      { type: 'word', name: `${subjectName} - Assignment Guide`, uploaded_at: '2026-04-05', doctor: 'Doctor Sara' },
      { type: 'video', name: `${subjectName} - Revision Session`, uploaded_at: '2026-04-10', doctor: 'Doctor Omar' }
    ];
    cardsHtml = previewMaterials.map(material => `
      <div class="subject-material-card" style="opacity:0.6;pointer-events:none;">
        <div class="subject-material-icon"><i class="fas ${iconByType[material.type] || 'fa-file'}"></i></div>
        <div class="subject-material-name">${material.name}</div>
        <div class="subject-material-date">${material.uploaded_at}</div>
        <div class="subject-material-date">Doctor: ${material.doctor}</div>
      </div>
    `).join('');
  }

  materialsSection.innerHTML = `
    <div class="subject-ui-card">
      <div class="subject-ui-title">المواد الدراسية</div>
      <div class="subject-materials-grid">${cardsHtml}</div>
      ${materials.length === 0 ? '<div class="subject-placeholder" style="opacity:0.6;">UI Preview / تجربة واجهة</div>' : ''}
    </div>
  `;
}

function renderSubjectExamsSection(subjectName) {
  const examsSection = document.querySelector('#subject-exams-section .card-body');
  if (!examsSection) return;

  const exams = [];
  let sourceRows = exams;
  let previewLabel = '';

  if (sourceRows.length === 0) {
    sourceRows = [
      { name: `${subjectName} Midterm`, date: '2026-05-02', status: 'upcoming', doctor: 'Doctor Ahmed', preview: true },
      { name: `${subjectName} Quiz`, date: '2026-04-24', status: 'completed', doctor: 'Doctor Sara', preview: true },
      { name: `${subjectName} Final`, date: '2026-06-15', status: 'upcoming', doctor: 'Doctor Omar', preview: true }
    ];
    previewLabel = '<div class="subject-placeholder" style="opacity:0.6;">UI Preview / تجربة واجهة</div>';
  }

  examsSection.innerHTML = `
    <div class="subject-ui-card">
      <div class="subject-ui-title">الاختبارات</div>
      <div class="subject-exams-list">
        <div class="subject-exam-row subject-exam-head">
          <div>Exam</div>
          <div>Date</div>
          <div>Status</div>
          <div>Doctor</div>
        </div>
        ${sourceRows.map(exam => `
          <div class="subject-exam-row" ${exam.preview ? 'style="opacity:0.6;pointer-events:none;"' : ''}>
            <div class="subject-exam-name">${exam.name || '—'}</div>
            <div class="subject-exam-date">${exam.date || '—'}</div>
            <div class="subject-exam-status ${exam.status === 'completed' ? 'completed' : 'upcoming'}">${exam.status || '—'}</div>
            <div class="subject-exam-date">Doctor: ${exam.doctor || 'Doctor'}</div>
          </div>
        `).join('')}
      </div>
      ${previewLabel}
    </div>
  `;
}

// ==========================================
// AT RISK MODAL
// ==========================================
async function openAtRiskModal() {
  const modal = document.getElementById('at-risk-modal');
  if (!modal) return;
  modal.style.display = 'flex';

  const tbody = document.getElementById('at-risk-tbody');
  if (tbody) {
    tbody.innerHTML = `<tr><td colspan="3" style="text-align:center;padding:20px;">${t('جاري التحميل...', 'Loading...')}</td></tr>`;
  }

  try {
    const subjectQuery = SELECTED_SUBJECT ? `?subject=${encodeURIComponent(SELECTED_SUBJECT)}` : '';
    const res = await apiFetch(`/dashboard/doctor/at-risk-list${subjectQuery}`);

    if (res.success && res.data && res.data.length > 0) {
      tbody.innerHTML = res.data.map(r => `
        <tr style="border-bottom: 1px solid rgba(255,255,255,0.05);">
          <td style="padding: 12px 10px; font-weight:700; color:var(--text-primary);">${r.name || '—'}</td>
          <td style="padding: 12px 10px; color:var(--text-secondary);">${r.level || '—'}</td>
          <td style="padding: 12px 10px; font-weight:900; color:var(--accent-red);">${r.streak}</td>
        </tr>
      `).join('');
    } else {
      tbody.innerHTML = `<tr><td colspan="3" style="text-align:center;padding:20px;color:var(--text-muted);">${t('لا يوجد طلاب في خطر حالياً', 'No at-risk students currently')}</td></tr>`;
    }
  } catch (e) {
    console.error(e);
    if (tbody) tbody.innerHTML = `<tr><td colspan="3" style="text-align:center;padding:20px;color:var(--accent-red);">${t('فشل تحميل البيانات', 'Failed to load data')}</td></tr>`;
  }
}

function closeAtRiskModal() {
  const modal = document.getElementById('at-risk-modal');
  if (modal) modal.style.display = 'none';
}

function exportAtRiskWord() {
  const subjectQuery = SELECTED_SUBJECT ? `?subject=${encodeURIComponent(SELECTED_SUBJECT)}` : '';
  window.location.href = `/export/at-risk-word${subjectQuery}&token=${localStorage.getItem('mushref_token')}`;
}

// ── GATE ATTENDANCE ────────────────────────────────────────────────────────────────────────────
const GATE_SEMESTER_START = new Date('2026-04-29');
const GATE_DAYS = ['السبت', 'الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس'];

function gateGetCurrentWeek() {
  const diff = Math.floor((new Date() - GATE_SEMESTER_START) / (7 * 24 * 3600 * 1000));
  return diff >= 0 ? diff + 1 : 1;
}

async function loadGateAttendance() {
  const root = document.getElementById('gate-attendance-root');
  if (!root) return;
  root.innerHTML = '<p style="color:var(--text-muted);padding:2rem;text-align:center"><i class="fas fa-spinner fa-spin"></i> جاري التحميل...</p>';

  try {
    const data = await apiFetch('/gate/my-attendance?_t=' + Date.now());
    if (!data) {
      console.error('loadGateAttendance: apiFetch returned null');
      return;
    }
    console.log('Gate data received:', JSON.stringify(data).substring(0, 200));
    renderGateAttendance(root, data);
  } catch (err) {
    root.innerHTML = '<p style="color:var(--text-muted);padding:2rem;text-align:center"><i class="fas fa-exclamation-triangle"></i> تعذّر تحميل البيانات</p>';
    console.error('Gate attendance error:', err);
  }
}

function renderGateAttendance(root, data) {
  const currentWeek = gateGetCurrentWeek();
  const weeks = data.weeks || [];

  let totalPresent = 0, totalDays = 0;
  weeks.forEach(w => {
    if (w.week_number <= currentWeek) {
      totalPresent += Object.values(w.days).filter(Boolean).length;
      totalDays += 6;
    }
  });
  const overallPct = totalDays > 0 ? Math.round(totalPresent / totalDays * 100) : 0;

  const initials = (data.student_name || '').split(' ').slice(0, 2).map(s => s[0]).join('');

  // Inject CSS directly for the gate redesign
  const styles = `
    <style id="gate-redesign-styles">
      :root {
        --gate-bg: #0d1117;
        --gate-card: #161b22;
        --gate-green: #00d4aa;
        --gate-amber: #f59e0b;
        --gate-gray: #6b7280;
        --gate-text-primary: #f0f6fc;
        --gate-text-secondary: #8b949e;
        --gate-border: rgba(255,255,255,0.08);
      }
      .gate-container {
        font-family: 'Cairo', sans-serif;
        direction: rtl;
        max-width: 1100px;
        margin: 0 auto;
        padding: 1.5rem 0;
      }
      .gate-stats-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        margin-bottom: 20px;
      }
      @media (max-width: 768px) {
        .gate-stats-grid { grid-template-columns: 1fr; }
      }
      .gate-stat-card {
        background: var(--gate-card);
        border: 1px solid var(--gate-border);
        border-radius: 12px;
        padding: 1.5rem;
        min-height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        position: relative;
        overflow: hidden;
      }
      .gate-stat-card::before {
        content: '';
        position: absolute;
        right: 0; top: 0; bottom: 0;
        width: 6px;
      }
      .gate-stat-card.present::before { background: var(--gate-green); }
      .gate-stat-card.absent::before { background: var(--gate-amber); }
      .gate-stat-card.pct::before { background: var(--gate-green); }
      .gate-stat-label {
        font-size: 16px;
        color: var(--gate-text-secondary);
        margin-bottom: 8px;
        font-weight: 600;
      }
      .gate-stat-value {
        font-size: 48px;
        font-weight: 800;
        color: var(--gate-text-primary);
        line-height: 1;
      }
      .gate-stat-card.pct .gate-stat-value {
        color: var(--gate-green);
      }
      .gate-summary-bar {
        background: var(--gate-card);
        border: 1px solid var(--gate-border);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 2rem;
      }
      .gate-progress-track {
        height: 12px;
        background: rgba(255,255,255,0.05);
        border-radius: 6px;
        margin-top: 15px;
        overflow: hidden;
      }
      .gate-progress-fill {
        height: 100%;
        background: var(--gate-green);
        border-radius: 6px;
        width: 0%;
        transition: width 1.5s cubic-bezier(0.4, 0, 0.2, 1);
      }
      .gate-weeks-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 16px;
      }
      @media (max-width: 1024px) { .gate-weeks-grid { grid-template-columns: repeat(4, 1fr); } }
      @media (max-width: 600px) { .gate-weeks-grid { grid-template-columns: repeat(2, 1fr); } }
      .gate-week-card {
        background: var(--gate-card);
        border: 1px solid var(--gate-border);
        border-radius: 12px;
        min-height: 160px;
        min-width: 140px;
        padding: 15px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        position: relative;
        opacity: 0;
        animation: fadeUp 0.5s forwards ease-out;
        transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
      }
      .gate-week-card:not(.future):hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.3);
        border-color: rgba(255,255,255,0.2);
      }
      .gate-week-card.current {
        border-color: var(--gate-green);
        box-shadow: 0 0 15px rgba(0, 212, 170, 0.15);
      }
      .gate-week-card.future {
        opacity: 0.35 !important;
        cursor: not-allowed;
      }
      .gate-week-card.past-perfect::after {
        content: '\\2713';
        position: absolute;
        top: 10px; left: 10px;
        background: var(--gate-green);
        color: #fff;
        width: 20px; height: 20px;
        border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 12px; font-weight: bold;
      }
      .gate-dots-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 8px 4px;
        margin: 15px 0;
        justify-items: center;
      }
      .gate-dot-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 4px;
      }
      .gate-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: rgba(255,255,255,0.1);
        transform: scale(0);
        animation: popIn 0.4s forwards cubic-bezier(0.175, 0.885, 0.32, 1.275);
      }
      .gate-dot.present { background: var(--gate-green); }
      .gate-dot-label {
        font-size: 10px;
        color: var(--gate-text-secondary);
      }
      @keyframes fadeUp {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
      }
      @keyframes popIn {
        0% { transform: scale(0); }
        100% { transform: scale(1); }
      }
      
      /* Popup Styles */
      .gate-popup-overlay {
        position: fixed; inset: 0;
        background: rgba(0,0,0,0.4);
        backdrop-filter: blur(5px);
        -webkit-backdrop-filter: blur(5px);
        display: flex; align-items: center; justify-content: center;
        z-index: 9999;
        opacity: 0; pointer-events: none;
        transition: opacity 0.3s ease;
      }
      .gate-popup-overlay.active {
        opacity: 1; pointer-events: auto;
      }
      .gate-popup-content {
        background: var(--gate-card);
        border: 1px solid var(--gate-border);
        border-radius: 16px;
        width: 90%; max-width: 400px;
        padding: 24px;
        direction: rtl;
        transform: translateY(100%);
        transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 20px 40px rgba(0,0,0,0.5);
      }
      .gate-popup-overlay.active .gate-popup-content {
        transform: translateY(0);
      }
      .gate-popup-header {
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 20px;
        border-bottom: 1px solid var(--gate-border);
        padding-bottom: 15px;
      }
      .gate-day-row {
        display: flex; justify-content: space-between; align-items: center;
        padding: 12px 16px;
        background: rgba(255,255,255,0.02);
        border: 1px solid var(--gate-border);
        border-radius: 10px;
        margin-bottom: 8px;
      }
      .gate-pill {
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px; font-weight: bold;
      }
      .gate-pill.green { background: rgba(0,212,170,0.15); color: var(--gate-green); }
      .gate-pill.red { background: rgba(245,158,11,0.15); color: var(--gate-amber); }
    </style>
  `;

  const headerHtml = `
    <div style="display:flex;align-items:center;gap:16px;margin-bottom:2rem">
      <div style="width:56px;height:56px;border-radius:50%;
                  background:rgba(0,212,170,0.1);
                  border:2px solid rgba(0,212,170,0.3);
                  display:flex;align-items:center;justify-content:center;
                  font-size:18px;font-weight:700;
                  color:var(--gate-green)">${initials}</div>
      <div>
        <div style="font-size:20px;font-weight:700;color:var(--gate-text-primary)">${data.student_name || ''}</div>
        <div style="font-size:14px;color:var(--gate-text-secondary);margin-top:4px">سجل الحضور عبر البوابات — الفصل الدراسي الحالي</div>
      </div>
    </div>
  `;

  const statsHtml = `
    <div class="gate-stats-grid">
      <div class="gate-stat-card present">
        <div class="gate-stat-label">أيام الحضور</div>
        <div class="gate-stat-value" data-target="${totalPresent}">0</div>
      </div>
      <div class="gate-stat-card absent">
        <div class="gate-stat-label">أيام الغياب</div>
        <div class="gate-stat-value" data-target="${totalDays - totalPresent}">0</div>
      </div>
      <div class="gate-stat-card pct">
        <div class="gate-stat-label">نسبة الحضور</div>
        <div class="gate-stat-value"><span data-target="${overallPct}">0</span>%</div>
      </div>
    </div>
  `;

  const summaryHtml = `
    <div class="gate-summary-bar">
      <div style="display:flex;justify-content:space-between;font-size:15px;color:var(--gate-text-primary);font-weight:600">
        <span>أنت حضرت ${totalPresent} يوم من أصل ${totalDays} يوم مُسجل</span>
        <span>${overallPct >= 75 ? 'عمل رائع، استمر!' : 'احذر، تحتاج لتحسين حضورك'}</span>
      </div>
      <div class="gate-progress-track">
        <div class="gate-progress-fill" id="gate-progress-fill"></div>
      </div>
    </div>
  `;

  const popupHtml = `
    <div id="gate-popup-overlay" class="gate-popup-overlay" onclick="gateClosePopup(event)">
      <div class="gate-popup-content" onclick="event.stopPropagation()">
        <div class="gate-popup-header">
          <div style="font-size:18px;font-weight:700;color:var(--gate-text-primary)" id="gate-popup-title">الأسبوع</div>
          <button onclick="gateClosePopup()" style="background:none;border:none;color:var(--gate-text-secondary);cursor:pointer;font-size:20px;padding:5px">&times;</button>
        </div>
        <div style="font-size:14px;color:var(--gate-text-secondary);margin-bottom:15px" id="gate-popup-subtitle"></div>
        <div id="gate-popup-days"></div>
      </div>
    </div>
  `;

  root.innerHTML = styles + `
    <div class="gate-container">
      ${headerHtml}
      ${statsHtml}
      ${summaryHtml}
      <div class="gate-weeks-grid" id="gate-weeks-grid"></div>
    </div>
    ${popupHtml}
  `;

  const grid = document.getElementById('gate-weeks-grid');
  const dayAbbrs = ['س', 'أ', 'ن', 'ث', 'ر', 'خ'];

  weeks.forEach((w, i) => {
    const isFuture = w.week_number > currentWeek;
    const isCurrent = w.week_number === currentWeek;
    const presentCount = Object.values(w.days).filter(Boolean).length;
    const pct = Math.round((presentCount / 6) * 100);
    const isPerfect = !isFuture && pct === 100;

    let classes = 'gate-week-card';
    if (isFuture) classes += ' future';
    if (isCurrent) classes += ' current';
    if (isPerfect) classes += ' past-perfect';

    let dotsHtml = '';
    GATE_DAYS.forEach((d, idx) => {
      const isPresent = w.days[d];
      const delay = (i * 0.05) + (idx * 0.05);
      dotsHtml += `
        <div class="gate-dot-container">
          <div class="gate-dot ${isPresent ? 'present' : ''}" style="animation-delay: ${delay}s"></div>
          <div class="gate-dot-label">${dayAbbrs[idx]}</div>
        </div>
      `;
    });

    const card = document.createElement('div');
    card.className = classes;
    card.style.animationDelay = `${i * 0.05}s`;

    let pctColor = isFuture ? 'var(--gate-gray)' : pct >= 75 ? 'var(--gate-green)' : pct >= 50 ? 'var(--gate-amber)' : '#ef4444';
    if (!isFuture && pct < 50) pctColor = '#ef4444';

    card.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
        <span style="font-size:16px;font-weight:700;color:var(--gate-text-primary)">أسبوع ${w.week_number}</span>
        <span style="font-size:22px;font-weight:800;color:${pctColor}">${isFuture ? '—' : pct + '%'}</span>
      </div>
      <div class="gate-dots-grid">${dotsHtml}</div>
    `;

    if (!isFuture) {
      card.style.cursor = 'pointer';
      card.onclick = () => gateOpenPopup(weeks, i);
    }
    grid.appendChild(card);
  });

  setTimeout(() => {
    document.getElementById('gate-progress-fill').style.width = overallPct + '%';

    document.querySelectorAll('.gate-stat-value[data-target], .gate-stat-value span[data-target]').forEach(el => {
      const target = parseInt(el.getAttribute('data-target'));
      let count = 0;
      const duration = 1000;
      const stepTime = Math.max(duration / (target || 1), 10);

      const counter = setInterval(() => {
        count += 1;
        if (count >= target) {
          el.innerText = target;
          clearInterval(counter);
        } else {
          el.innerText = count;
        }
      }, stepTime);
      if (target === 0) el.innerText = 0;
    });
  }, 100);
}

function gateOpenPopup(weeks, idx) {
  const w = weeks[idx];
  const presentCount = Object.values(w.days).filter(Boolean).length;
  const pct = Math.round((presentCount / 6) * 100);

  document.getElementById('gate-popup-title').textContent = 'أسبوع ' + w.week_number;
  document.getElementById('gate-popup-subtitle').textContent = `نسبة الحضور: ${pct}% (${presentCount} من 6 أيام)`;

  document.getElementById('gate-popup-days').innerHTML = GATE_DAYS.map(d => {
    const isPresent = w.days[d];
    return `
      <div class="gate-day-row">
        <span style="font-size:15px;color:var(--gate-text-primary);font-weight:600">${d}</span>
        <span class="gate-pill ${isPresent ? 'green' : 'red'}">${isPresent ? 'حاضر' : 'غائب'}</span>
      </div>
    `;
  }).join('');

  document.getElementById('gate-popup-overlay').classList.add('active');
}

function gateClosePopup(e) {
  if (e && e.target !== document.getElementById('gate-popup-overlay')) return;
  document.getElementById('gate-popup-overlay').classList.remove('active');
}
// ── END GATE ATTENDANCE ───────────────────────────────────────────────────────────────────────────

// ==========================================
// GRADES COMPONENT MANAGEMENT
// ==========================================
window.gradeComponents = window.gradeComponents || [];

function addGradeComponent() {
  const nameInput = document.getElementById('new-comp-name');
  const maxInput = document.getElementById('new-comp-max');

  const name = nameInput.value.trim();
  const max = parseInt(maxInput.value, 10);

  if (!name || isNaN(max) || max <= 0) {
    if (typeof showToast === 'function') {
      showToast(t('الرجاء إدخال اسم التقييم والدرجة العظمى', 'Please enter component name and max score'), 'error');
    } else {
      alert('الرجاء إدخال اسم التقييم والدرجة العظمى');
    }
    return;
  }

  const colId = 'comp-' + Date.now();
  const compConfig = { id: colId, name, max };

  // Save component config
  window.gradeComponents.push(compConfig);

  // Add badge to the UI
  const list = document.getElementById('components-list');
  if (list) {
    const badge = document.createElement('span');
    badge.className = 'badge';
    badge.style.cssText = 'background: rgba(0, 212, 170, 0.15); color: var(--accent-green); padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: bold; border: 1px solid rgba(0, 212, 170, 0.3); display: inline-flex; align-items: center; gap: 6px; cursor: pointer;';

    const textSpan = document.createElement('span');
    textSpan.textContent = `${name} (${max})`;
    badge.appendChild(textSpan);

    const delBtn = document.createElement('i');
    delBtn.className = 'fas fa-times';
    delBtn.style.cursor = 'pointer';
    delBtn.style.marginLeft = '4px';
    badge.appendChild(delBtn);

    list.appendChild(badge);

    // Delete action
    delBtn.onclick = function (e) {
      e.stopPropagation();
      badge.remove();
      window.gradeComponents = window.gradeComponents.filter(c => c.id !== colId);
      const th = document.getElementById(`th-${colId}`);
      if (th) th.remove();
      const tds = document.querySelectorAll(`.td-${colId}`);
      tds.forEach(td => td.remove());

      const tbody = document.getElementById('grades-tbody');
      if (tbody) {
        const rows = tbody.querySelectorAll('tr');
        if (rows.length === 1 && rows[0].querySelector('td[colspan]')) {
          const td = rows[0].querySelector('td[colspan]');
          td.colSpan = parseInt(td.colSpan, 10) - 1;
        }
      }
    };

    // Double click to edit
    badge.ondblclick = function (e) {
      e.stopPropagation();
      const currentText = compConfig.name;
      const input = document.createElement('input');
      input.type = 'text';
      input.value = currentText;
      input.style.cssText = 'background: transparent; border: none; color: inherit; font: inherit; outline: none; width: 60px; text-align: center; border-bottom: 1px solid currentColor; margin: 0 4px;';

      textSpan.style.display = 'none';
      badge.insertBefore(input, delBtn);
      input.focus();

      function saveEdit() {
        const newName = input.value.trim();
        if (newName) {
          compConfig.name = newName;
          textSpan.textContent = `${newName} (${compConfig.max})`;
          const th = document.getElementById(`th-${colId}`);
          if (th) th.textContent = `${newName} (${compConfig.max})`;
          const tds = document.querySelectorAll(`.td-${colId} input`);
          tds.forEach(inpt => inpt.setAttribute('data-comp', newName));
        }
        input.remove();
        textSpan.style.display = '';
      }

      input.onblur = saveEdit;
      input.onkeydown = function (e) {
        if (e.key === 'Enter') {
          input.blur();
        }
      };
    };
  }

  // Add new column to the table header
  const theadTr = document.querySelector('#grades-thead tr');
  if (theadTr) {
    const ths = theadTr.querySelectorAll('th');
    const newTh = document.createElement('th');
    newTh.id = `th-${colId}`;
    newTh.textContent = `${name} (${max})`;
    if (ths.length > 0) {
      theadTr.insertBefore(newTh, ths[ths.length - 1]);
    } else {
      theadTr.appendChild(newTh);
    }
  }

  // Add new cell to table body rows
  const tbody = document.getElementById('grades-tbody');
  if (tbody) {
    const rows = tbody.querySelectorAll('tr');
    if (rows.length === 1 && rows[0].querySelector('td[colspan]')) {
      // Empty state row
      const td = rows[0].querySelector('td[colspan]');
      td.colSpan = parseInt(td.colSpan, 10) + 1;
    } else {
      // Student rows
      rows.forEach(row => {
        const tds = row.querySelectorAll('td');
        const newTd = document.createElement('td');
        newTd.className = `td-${colId}`;
        newTd.innerHTML = `<input type="number" min="0" max="${max}" class="grade-input filter-select" data-comp="${name}" style="width: 60px; padding: 4px; text-align: center;">`;
        if (tds.length > 0) {
          row.insertBefore(newTd, tds[tds.length - 1]);
        } else {
          row.appendChild(newTd);
        }
      });
    }
  }

  // Reset inputs
  nameInput.value = '';
  maxInput.value = '';
}

// ==========================================
// ACADEMIC DRIVE
// ==========================================
let currentDriveSubject = "";
async function initDrive() {
  const select = document.getElementById('drive-subject-filter');
  if (!select) return;
  if (select.options.length <= 1) {
    try {
      const data = await apiFetch('/dashboard/me');
      select.innerHTML = '<option value="">اختر المادة</option>';
      if (data.subjects) {
        data.subjects.forEach(s => {
          select.innerHTML += `<option value="${s.name}">${s.display}</option>`;
        });
        if (data.subjects.length > 0) {
          select.value = data.subjects[0].name;
          loadDriveData(data.subjects[0].name);
        }
      }
    } catch (e) {
      console.error(e);
    }
  } else if (select.value) {
    loadDriveData(select.value);
  }
}

async function loadDriveData(subject) {
  currentDriveSubject = subject;
  const wrapper = document.getElementById('drive-content-wrapper');
  if (!subject) {
    wrapper.style.display = 'none';
    return;
  }
  wrapper.style.display = 'grid';

  await Promise.all([
    fetchDriveMaterials(subject),
    fetchDriveVideos(subject),
    fetchDriveExams(subject),
    fetchDriveAnnouncements(subject)
  ]);
}

async function fetchDriveMaterials(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/files?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('drive-materials-list');
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;">
        <div>
          <strong style="display:block;font-size:13px;"><i class="fas fa-file-pdf" style="color:#e53935;"></i> ${m.title}</strong>
          <span style="font-size:11px;color:var(--text-muted);">${m.file_size} | ${m.description || ''}</span>
        </div>
        <div>
          <a href="${m.storage_url}" download class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-download"></i></a>
          <button onclick="deleteDriveItem('${m._id}')" class="btn-action" style="background:var(--accent-red);color:white;padding:4px 8px;font-size:11px;"><i class="fas fa-trash"></i></button>
        </div>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لا توجد مواد تعليمية</div>';
  } catch (e) { console.error(e); }
}

async function fetchDriveVideos(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/videos?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('drive-videos-list');
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;">
        <div>
          <strong style="display:block;font-size:13px;"><i class="fas fa-play-circle" style="color:var(--accent-cyan);"></i> ${m.title}</strong>
          <span style="font-size:11px;color:var(--text-muted);">${m.video_type === 'youtube' ? 'YouTube' : 'رفع مباشر'}</span>
        </div>
        <div>
          <a href="${m.url}" target="_blank" class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-eye"></i></a>
          <button onclick="deleteDriveItem('${m._id}')" class="btn-action" style="background:var(--accent-red);color:white;padding:4px 8px;font-size:11px;"><i class="fas fa-trash"></i></button>
        </div>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لا توجد فيديوهات</div>';
  } catch (e) { console.error(e); }
}

async function fetchDriveExams(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/exams?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('drive-exams-list');
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;">
        <div>
          <strong style="display:block;font-size:13px;"><i class="fas fa-file-signature" style="color:var(--accent-green);"></i> ${m.title} <span style="background:rgba(0, 230, 118, 0.15);color:var(--accent-green);padding:2px 6px;border-radius:10px;font-size:9px;">${m.category}</span></strong>
          <span style="font-size:11px;color:var(--text-muted);">${m.description}</span>
        </div>
        <div>
          ${m.storage_url ? `<a href="${m.storage_url}" download class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-download"></i></a>` : ''}
          <button onclick="deleteDriveItem('${m._id}')" class="btn-action" style="background:var(--accent-red);color:white;padding:4px 8px;font-size:11px;"><i class="fas fa-trash"></i></button>
        </div>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لا توجد امتحانات</div>';
  } catch (e) { console.error(e); }
}

async function fetchDriveAnnouncements(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/announcements?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('drive-announcements-list');
    const priorityColors = { 'عادي': 'var(--text-secondary)', 'مهم': 'var(--accent-orange)', 'عاجل': 'var(--accent-red)' };
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:start;justify-content:space-between;border-right:3px solid ${priorityColors[m.priority] || 'var(--text-secondary)'}">
        <div style="width:100%;padding-right:8px;">
          <strong style="display:block;font-size:13px;">${m.title} <span style="font-size:10px;opacity:0.7;">(${m.priority})</span></strong>
          <span style="font-size:12px;color:var(--text-muted);display:block;margin-top:4px;">${m.body}</span>
          <div style="font-size:10px;color:var(--text-muted);margin-top:6px;text-align:left;">${new Date(m.created_at).toLocaleDateString('ar')}</div>
        </div>
        <button onclick="deleteDriveItem('${m._id}')" class="btn-action" style="background:var(--accent-red);color:white;padding:4px 8px;font-size:11px;"><i class="fas fa-trash"></i></button>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لا توجد إعلانات</div>';
  } catch (e) { console.error(e); }
}

async function deleteDriveItem(id) {
  if (!confirm(t('تأكيد الحذف؟', 'Confirm deletion?'))) return;
  try {
    await apiFetch(`/dashboard/drive/${id}`, { method: 'DELETE' });
    showToast(t('تم الحذف بنجاح', 'Deleted successfully'), 'success');
    loadDriveData(currentDriveSubject);
  } catch (e) { showToast(e.message, 'error'); }
}

async function uploadDriveMaterial(e) {
  e.preventDefault();
  if (!currentDriveSubject) return showToast('اختر المادة أولاً', 'warning');
  const form = e.target;
  const fd = new FormData();
  fd.append('subject_name', currentDriveSubject);
  fd.append('title', document.getElementById('mat-title').value);
  fd.append('description', document.getElementById('mat-desc').value);
  fd.append('file', document.getElementById('mat-file').files[0]);

  const btn = form.querySelector('button');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الرفع...';
  try {
    await apiFetch('/dashboard/drive/upload', { method: 'POST', body: fd });
    showToast('تم الرفع بنجاح', 'success');
    form.reset();
    fetchDriveMaterials(currentDriveSubject);
  } catch (err) { showToast(err.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '<i class="fas fa-upload"></i> رفع ملف'; }
}

async function uploadDriveVideo(e) {
  e.preventDefault();
  if (!currentDriveSubject) return showToast('اختر المادة أولاً', 'warning');
  const form = e.target;
  const fd = new FormData();
  fd.append('subject_name', currentDriveSubject);
  fd.append('title', document.getElementById('vid-title').value);
  const type = document.getElementById('vid-type').value;
  fd.append('video_type', type);
  if (type === 'upload') {
    fd.append('file', document.getElementById('vid-file').files[0]);
  } else {
    fd.append('url', document.getElementById('vid-url').value);
  }

  const btn = form.querySelector('button');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الإضافة...';
  try {
    await apiFetch('/dashboard/drive/video', { method: 'POST', body: fd });
    showToast('تمت الإضافة بنجاح', 'success');
    form.reset();
    document.getElementById('vid-file-wrap').style.display = 'none';
    document.getElementById('vid-url-wrap').style.display = 'block';
    fetchDriveVideos(currentDriveSubject);
  } catch (err) { showToast(err.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '<i class="fas fa-plus"></i> إضافة فيديو'; }
}

async function uploadDriveExam(e) {
  e.preventDefault();
  if (!currentDriveSubject) return showToast('اختر المادة أولاً', 'warning');
  const form = e.target;
  const fd = new FormData();
  fd.append('subject_name', currentDriveSubject);
  fd.append('title', document.getElementById('ex-title').value);
  fd.append('category', document.getElementById('ex-category').value);
  fd.append('due_date', document.getElementById('ex-date').value);
  const file = document.getElementById('ex-file').files[0];
  if (file) fd.append('file', file);

  const btn = form.querySelector('button');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الإضافة...';
  try {
    await apiFetch('/dashboard/drive/exam', { method: 'POST', body: fd });
    showToast('تمت الإضافة بنجاح', 'success');
    form.reset();
    fetchDriveExams(currentDriveSubject);
  } catch (err) { showToast(err.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '<i class="fas fa-upload"></i> إضافة امتحان/واجب'; }
}

async function uploadDriveAnnouncement(e) {
  e.preventDefault();
  if (!currentDriveSubject) return showToast('اختر المادة أولاً', 'warning');
  const form = e.target;
  const payload = {
    subject_name: currentDriveSubject,
    title: document.getElementById('ann-title').value,
    priority: document.getElementById('ann-priority').value,
    body: document.getElementById('ann-body').value
  };

  const btn = form.querySelector('button');
  btn.disabled = true;
  btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> جاري الإضافة...';
  try {
    await apiFetch('/dashboard/drive/announcement', { method: 'POST', body: JSON.stringify(payload) });
    showToast('تم النشر بنجاح', 'success');
    form.reset();
    fetchDriveAnnouncements(currentDriveSubject);
  } catch (err) { showToast(err.message, 'error'); }
  finally { btn.disabled = false; btn.innerHTML = '<i class="fas fa-paper-plane"></i> نشر إعلان'; }
}

// Notifications Polling
setInterval(async () => {
  if (TOKEN && CURRENT_USER) {
    try {
      const res = await apiFetch('/dashboard/drive/notifications/unread');
      const badge = document.getElementById('drive-notif-badge');
      if (badge) {
        if (res.count > 0) {
          badge.textContent = res.count;
          badge.style.display = 'block';
        } else {
          badge.style.display = 'none';
        }
      }
    } catch (e) { }
  }
}, 60000);

// ==========================================
// STUDENT ACADEMIC DRIVE
// ==========================================
async function loadStudentDrive() {
  const select = document.getElementById('s-drive-subject-filter');
  if (!select) return;

  if (select.options.length <= 1) {
    try {
      const data = await apiFetch('/dashboard/student/me');
      select.innerHTML = '<option value="">اختر المادة</option>';
      if (data.subjects) {
        data.subjects.forEach(s => {
          select.innerHTML += `<option value="${s.subject}">${s.subject}</option>`;
        });
        if (data.subjects.length > 0) {
          select.value = data.subjects[0].subject;
          loadStudentDriveData(data.subjects[0].subject);
        }
      }
    } catch (e) {
      console.error(e);
    }
  } else if (select.value) {
    loadStudentDriveData(select.value);
  }
}

async function loadStudentDriveData(subject) {
  const wrapper = document.getElementById('s-drive-content-wrapper');
  if (!subject) {
    wrapper.style.display = 'none';
    return;
  }
  wrapper.style.display = 'grid';

  await Promise.all([
    fetchStudentDriveMaterials(subject),
    fetchStudentDriveVideos(subject),
    fetchStudentDriveExams(subject),
    fetchStudentDriveAnnouncements(subject)
  ]);
}

async function fetchStudentDriveMaterials(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/files?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('s-drive-materials-list');
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;">
        <div>
          <strong style="display:block;font-size:13px;"><i class="fas fa-file-pdf" style="color:#e53935;"></i> ${m.title}</strong>
          <span style="font-size:11px;color:var(--text-muted);">${m.file_size} | ${m.description || ''}</span>
        </div>
        <a href="${m.storage_url}" download class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-download"></i> تحميل</a>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لم يتم رفع محتوى لهذه المادة بعد</div>';
  } catch (e) { console.error(e); }
}

async function fetchStudentDriveVideos(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/videos?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('s-drive-videos-list');
    list.innerHTML = res.data.map(m => {
      let ytEmbed = '';
      if (m.video_type === 'youtube' && m.url) {
        let embedUrl = m.url;
        if (m.url.includes('watch?v=')) {
          embedUrl = m.url.replace('watch?v=', 'embed/');
          const ampersandPos = embedUrl.indexOf('&');
          if (ampersandPos !== -1) embedUrl = embedUrl.substring(0, ampersandPos);
        } else if (m.url.includes('youtu.be/')) {
          embedUrl = m.url.replace('youtu.be/', 'youtube.com/embed/');
        }
        ytEmbed = `
        <div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:10px;">
          <iframe src="${embedUrl}" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allowfullscreen></iframe>
        </div>`;
      }
      return `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;flex-direction:column;">
        <div style="display:flex;align-items:center;justify-content:space-between;">
          <div>
            <strong style="display:block;font-size:13px;"><i class="fas fa-play-circle" style="color:var(--accent-cyan);"></i> ${m.title}</strong>
            <span style="font-size:11px;color:var(--text-muted);">${m.video_type === 'youtube' ? 'YouTube' : 'فيديو مرفع'}</span>
          </div>
          ${m.video_type !== 'youtube' ? `<a href="${m.url}" target="_blank" class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-eye"></i> مشاهدة</a>` : ''}
        </div>
        ${ytEmbed}
      </div>`;
    }).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لم يتم رفع محتوى لهذه المادة بعد</div>';
  } catch (e) { console.error(e); }
}

async function fetchStudentDriveExams(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/exams?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('s-drive-exams-list');
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;">
        <div>
          <strong style="display:block;font-size:13px;"><i class="fas fa-file-signature" style="color:var(--accent-green);"></i> ${m.title} <span style="background:rgba(0, 230, 118, 0.15);color:var(--accent-green);padding:2px 6px;border-radius:10px;font-size:9px;">${m.category}</span></strong>
          <span style="font-size:11px;color:var(--text-muted);">${m.description}</span>
        </div>
        ${m.storage_url ? `<a href="${m.storage_url}" download class="btn-action btn-secondary" style="padding:4px 8px;font-size:11px;"><i class="fas fa-download"></i> تحميل</a>` : ''}
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لم يتم رفع محتوى لهذه المادة بعد</div>';
  } catch (e) { console.error(e); }
}

async function fetchStudentDriveAnnouncements(subject) {
  try {
    const res = await apiFetch(`/dashboard/drive/announcements?subject=${encodeURIComponent(subject)}`);
    const list = document.getElementById('s-drive-announcements-list');
    const priorityColors = { 'عادي': 'var(--text-secondary)', 'مهم': 'var(--accent-orange)', 'عاجل': 'var(--accent-red)' };
    list.innerHTML = res.data.map(m => `
      <div style="background:var(--bg-secondary);padding:10px;border-radius:8px;display:flex;align-items:start;justify-content:space-between;border-right:3px solid ${priorityColors[m.priority] || 'var(--text-secondary)'}">
        <div style="width:100%;padding-right:8px;">
          <strong style="display:block;font-size:13px;">${m.title} <span style="font-size:10px;opacity:0.7;">(${m.priority})</span></strong>
          <span style="font-size:12px;color:var(--text-muted);display:block;margin-top:4px;">${m.body}</span>
          <div style="font-size:10px;color:var(--text-muted);margin-top:6px;text-align:left;">${new Date(m.created_at).toLocaleDateString('ar')}</div>
        </div>
      </div>
    `).join('') || '<div style="color:var(--text-muted);text-align:center;font-size:12px;padding:10px;">لم يتم رفع محتوى لهذه المادة بعد</div>';
  } catch (e) { console.error(e); }
}
```

## frontend/static/default_avatar.svg
- **Description:** Source code and definitions for `frontend/static/default_avatar.svg`.

```text
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><metadata xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/"><rdf:RDF><rdf:Description><dc:title>Initials</dc:title><dc:creator>DiceBear</dc:creator><dc:source xsi:type="dcterms:URI">https://github.com/dicebear/dicebear</dc:source><dcterms:license xsi:type="dcterms:URI">https://creativecommons.org/publicdomain/zero/1.0/</dcterms:license><dc:rights>„Initials” (https://github.com/dicebear/dicebear) by „DiceBear”, licensed under „CC0 1.0” (https://creativecommons.org/publicdomain/zero/1.0/)</dc:rights></rdf:Description></rdf:RDF></metadata><mask id="viewboxMask"><rect width="100" height="100" rx="0" ry="0" x="0" y="0" fill="#fff" /></mask><g mask="url(#viewboxMask)"><rect fill="#0ea5e9" width="100" height="100" x="0" y="0" /><text x="50%" y="50%" font-family="Arial, sans-serif" font-size="50" font-weight="400" fill="#ffffff" text-anchor="middle" dy="17.800">US</text></g></svg>
```

## frontend/static/js/core/api.js
- **Description:** Source code and definitions for `frontend/static/js/core/api.js`.

```javascript
// ==========================================
// api.js — All API calls for Mushref System
// Single source of truth for fetch()
// ==========================================

// Base API URL — empty string means same origin
const API = '';

// Token reference — set after login
let TOKEN = localStorage.getItem('mushref_token') || null;

/**
 * @description Updates the token (called after login/logout)
 * @param {string|null} newToken
 */
function setToken(newToken) {
    TOKEN = newToken;
}

/**
 * @description Gets the current token
 * @returns {string|null}
 */
function getToken() {
    return TOKEN;
}

/**
 * @description Core fetch wrapper — all API calls go through here
 * @param {string} path - API endpoint path e.g. '/dashboard/me'
 * @param {object} options - fetch options (method, body, headers)
 * @returns {Promise<any>} - parsed JSON response
 */
async function apiFetch(path, options = {}) {
    const headers = {};

    if (!(options.body instanceof FormData)) {
        headers['Content-Type'] = 'application/json';
    }

    if (TOKEN) headers['Authorization'] = `Bearer ${TOKEN}`;

    try {
        const res = await fetch(API + path, {
            ...options,
            headers: { ...headers, ...(options.headers || {}) }
        });

        const contentType = res.headers.get('content-type');
        if (!contentType || !contentType.includes('application/json')) {
            console.warn(`[API Warning] Server returned non-JSON for ${path}`);
            throw new Error('Server error (Check console)');
        }

        const data = await res.json();

        // Return 403/409 data as-is so callers can handle error types
        if (res.status === 403 || res.status === 409) {
            return data;
        }

        if (!res.ok) throw new Error(data.message || `HTTP ${res.status}`);
        return data;

    } catch (e) {
        console.error('[API Error]', path, e.message);
        throw e;
    }
}

/**
 * @description Exports current active session as Excel file
 * @returns {Promise<void>}
 */
async function exportCurrentSession() {
    try {
        const token = localStorage.getItem('mushref_token') || TOKEN;
        const res = await fetch(`${API}/export/current`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (!res.ok) {
            const data = await res.json().catch(() => ({}));
            throw new Error(data.message || 'فشل التصدير');
        }

        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;

        const contentDisposition = res.headers.get('content-disposition');
        let filename = 'حضور.xlsx';
        if (contentDisposition) {
            const match = contentDisposition.match(/filename\*?=(?:UTF-8''|"?)([^"\s;]+)/i);
            if (match) filename = decodeURIComponent(match[1]);
        }

        a.download = filename;
        a.click();
        URL.revokeObjectURL(url);
        showToast('تم تصدير ملف Excel بنجاح ✅', 'success');

    } catch (e) {
        showToast('خطأ في التصدير: ' + e.message, 'error');
    }
}

/**
 * @description Exports attendance for a specific session as Excel file
 * @param {number} sessionId
 * @returns {Promise<void>}
 */
async function exportAttendance(sessionId = 1) {
    try {
        const res = await fetch(`${API}/export/attendance/${sessionId}`, {
            headers: { 'Authorization': `Bearer ${TOKEN}` }
        });

        if (!res.ok) throw new Error('فشل التصدير');

        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `attendance_${sessionId}.xlsx`;
        a.click();
        URL.revokeObjectURL(url);
        showToast('تم تصدير الملف بنجاح ✅', 'success');

    } catch (e) {
        showToast('خطأ في التصدير: ' + e.message, 'error');
    }
}
```

## frontend/static/style.css
- **Description:** Source code and definitions for `frontend/static/style.css`.

```css
/* ============================================================
   GLASSMORPHISM DESIGN SYSTEM — MUSHREF
   ============================================================ */
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700;900&display=swap');

:root {
  /* Brand palette — Modern Minimal */
  --accent-cyan: #22d3ee;
  --accent-green: #34d399;
  --accent-red: #f87171;
  --accent-orange: #fb923c;
  --accent-purple: #a78bfa;
  --accent-pink: #f472b6;

  /* Glass tokens */
  --glass-bg: rgba(255, 255, 255, 0.04);
  --glass-bg-dark: rgba(10, 14, 40, 0.55);
  --glass-border: rgba(255, 255, 255, 0.08);
  --glass-border-strong: rgba(34, 211, 238, 0.18);
  --glass-shadow: 0 4px 24px rgba(0, 0, 0, 0.35);
  --glass-blur: blur(20px);

  /* Surface colors */
  --bg-primary: #0a0f1e;
  --bg-secondary: rgba(255, 255, 255, 0.03);
  --bg-card: rgba(255, 255, 255, 0.05);
  --bg-card-hover: rgba(255, 255, 255, 0.08);
  --bg-sidebar: rgba(10, 15, 30, 0.88);
  --text-primary: #f0f4ff;
  --text-secondary: #8b99b8;
  --text-muted: #4a5580;
  --border: rgba(255, 255, 255, 0.08);
  --border-light: rgba(255, 255, 255, 0.04);
  --sidebar-w: 240px;
  --radius: 16px;
  --radius-sm: 10px;
}

/* =========================================================
   RESET & BASE
   ========================================================= */
*,
*::before,
*::after {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Cairo', sans-serif;
  background: var(--bg-primary);
  color: var(--text-primary);
  min-height: 100vh;
  overflow-x: hidden;
}

/* =========================================================
   GLOBAL BACKGROUND — Clean deep-navy, no grid, no orbs
   ========================================================= */
body::before {
  content: '';
  position: fixed;
  inset: 0;
  z-index: -2;
  background:
    radial-gradient(ellipse 70% 50% at 15% 20%, rgba(0, 180, 255, 0.10) 0%, transparent 65%),
    radial-gradient(ellipse 55% 45% at 85% 80%, rgba(0, 100, 200, 0.09) 0%, transparent 60%),
    linear-gradient(160deg, #050d1e 0%, #091428 45%, #060f1c 80%, #040c18 100%);
  animation: bgBreathe 12s ease-in-out infinite alternate;
}

@keyframes bgBreathe {
  0% {
    opacity: 1;
  }

  100% {
    opacity: 0.93;
  }
}

/* No body::after needed — keeping layer clean */
body::after {
  content: none;
}

/* =========================================================
   SCROLLBAR
   ========================================================= */
::-webkit-scrollbar {
  width: 5px;
}

::-webkit-scrollbar-track {
  background: transparent;
}

::-webkit-scrollbar-thumb {
  background: rgba(0, 212, 255, 0.25);
  border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
  background: rgba(0, 212, 255, 0.45);
}

/* =========================================================
   GLASS CARD MIXIN (applied via class or shared rules)
   ========================================================= */
.glass {
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  backdrop-filter: var(--glass-blur);
  -webkit-backdrop-filter: var(--glass-blur);
  box-shadow: var(--glass-shadow);
  border-radius: var(--radius);
}

/* =========================================================
   LOGIN PAGE
   ========================================================= */
#login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

/* Background inner glow — two soft ellipses only, no grid */
.login-bg {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background:
    radial-gradient(ellipse 55% 40% at 20% 15%, rgba(0, 160, 255, 0.10) 0%, transparent 65%),
    radial-gradient(ellipse 40% 35% at 82% 85%, rgba(0, 80, 200, 0.08) 0%, transparent 60%);
}

/* login-grid kept in HTML but visually hidden */
.login-grid {
  display: none;
}

/* .orb elements — replaced with subtle static glows */
.orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(90px);
  pointer-events: none;
}

.orb-1 {
  width: 380px;
  height: 380px;
  background: radial-gradient(circle, rgba(0, 150, 255, 0.12), transparent 70%);
  top: -80px;
  left: -80px;
}

.orb-2 {
  width: 300px;
  height: 300px;
  background: radial-gradient(circle, rgba(0, 60, 180, 0.10), transparent 70%);
  bottom: -60px;
  right: -60px;
}

/* ── Language toggle ── */
.lang-toggle {
  position: absolute;
  top: 22px;
  left: 22px;
  display: flex;
  gap: 4px;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  padding: 4px;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.lang-btn {
  padding: 5px 13px;
  border: none;
  border-radius: 7px;
  background: transparent;
  color: rgba(255, 255, 255, 0.45);
  font-family: 'Cairo', sans-serif;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 5px;
}

.lang-btn.active {
  background: linear-gradient(135deg, #0099cc, #006699);
  color: #fff;
  box-shadow: 0 2px 10px rgba(0, 153, 204, 0.35);
}

.lang-btn:hover:not(.active) {
  background: rgba(255, 255, 255, 0.07);
  color: rgba(255, 255, 255, 0.75);
}

/* ── Login card ── */
.login-box {
  position: relative;
  z-index: 10;
  width: 420px;
  max-width: 95%;
  /* Strong contrast card: semi-opaque dark panel over the navy bg */
  background: rgba(8, 18, 40, 0.82);
  border: 1px solid rgba(0, 140, 255, 0.18);
  backdrop-filter: blur(20px) saturate(130%);
  -webkit-backdrop-filter: blur(20px) saturate(130%);
  border-radius: 20px;
  padding: 44px 40px 40px;
  box-shadow:
    0 0 0 1px rgba(0, 120, 220, 0.08) inset,
    0 20px 60px rgba(0, 0, 0, 0.70),
    0 0 40px rgba(0, 100, 255, 0.06);
  animation: fadeInUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) both;
  overflow: hidden;
}

/* Subtle top-edge accent line */
.login-box::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent 5%, #0099cc 40%, #00d4ff 60%, transparent 95%);
  opacity: 0.7;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(24px) scale(0.98);
  }

  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

/* ── Logo ── */
.login-logo {
  text-align: center;
  margin-bottom: 30px;
}

.login-logo img {
  display: block;
  margin: 0 auto 14px;
  width: 120px;
  height: 120px;
  object-fit: contain;
  filter: drop-shadow(0 0 14px rgba(0, 180, 255, 0.40));
  border-radius: 50%;
}

.login-logo .logo-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #0099cc, #0055aa);
  border-radius: 16px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  color: white;
  margin-bottom: 12px;
  box-shadow: 0 6px 24px rgba(0, 153, 204, 0.40);
}

.login-logo h1 {
  font-size: 28px;
  font-weight: 900;
  color: #ffffff;
  letter-spacing: 0.5px;
  margin-bottom: 4px;
}

.login-logo p {
  color: rgba(150, 190, 230, 0.75);
  font-size: 13px;
  margin-top: 2px;
}

/* ── Role tabs ── */
.login-role-tabs {
  display: flex;
  gap: 6px;
  margin-bottom: 26px;
  background: rgba(0, 0, 0, 0.30);
  border-radius: 11px;
  padding: 4px;
  border: 1px solid rgba(255, 255, 255, 0.07);
}

.role-tab {
  flex: 1;
  padding: 9px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  font-weight: 600;
  background: transparent;
  color: rgba(255, 255, 255, 0.40);
  transition: all 0.22s;
}

.role-tab.active {
  background: linear-gradient(135deg, rgba(0, 153, 204, 0.30), rgba(0, 80, 180, 0.20));
  color: #5dd5ff;
  border: 1px solid rgba(0, 180, 255, 0.28);
  box-shadow: 0 0 10px rgba(0, 180, 255, 0.12) inset;
}

.role-tab:hover:not(.active) {
  background: rgba(255, 255, 255, 0.05);
  color: rgba(255, 255, 255, 0.65);
}

/* ── Form groups ── */
.form-group {
  margin-bottom: 20px;
  position: relative;
}

.form-group label {
  display: block;
  font-size: 11px;
  font-weight: 700;
  color: rgba(140, 180, 220, 0.80);
  margin-bottom: 8px;
  letter-spacing: 0.8px;
  text-transform: uppercase;
}

.input-wrap {
  position: relative;
}

.input-wrap i {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: rgba(255, 255, 255, 0.22);
  font-size: 14px;
  pointer-events: none;
  transition: color 0.22s;
}

.input-wrap input {
  width: 100%;
  padding: 13px 44px 13px 16px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.10);
  border-radius: 10px;
  color: #e8f0ff;
  font-family: 'Cairo', sans-serif;
  font-size: 14px;
  transition: all 0.25s;
  outline: none;
}

.input-wrap input:focus {
  border-color: #0099cc;
  background: rgba(0, 153, 204, 0.07);
  box-shadow: 0 0 0 3px rgba(0, 153, 204, 0.14);
}

.input-wrap input:focus~i {
  color: #0099cc;
}

.input-wrap input::placeholder {
  color: rgba(255, 255, 255, 0.20);
}

/* ── Form extras ── */
.form-extras {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 26px;
  font-size: 13px;
}

.remember-me {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.remember-me input[type=checkbox] {
  width: 15px;
  height: 15px;
  accent-color: #0099cc;
  cursor: pointer;
}

.remember-me span {
  color: rgba(180, 210, 240, 0.65);
  font-size: 12px;
}

.forgot-link {
  color: #3bbfea;
  text-decoration: none;
  font-size: 12px;
  font-weight: 600;
  transition: all 0.2s;
}

.forgot-link:hover {
  color: #00d4ff;
}

/* ── Login button ── */
.btn-login {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #0077bb 0%, #0099cc 55%, #00c4e8 100%);
  border: none;
  border-radius: 11px;
  color: #ffffff;
  font-family: 'Cairo', sans-serif;
  font-size: 15px;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.25s;
  box-shadow: 0 4px 18px rgba(0, 153, 204, 0.38);
  letter-spacing: 0.3px;
  position: relative;
  overflow: hidden;
}

.btn-login::after {
  content: '';
  position: absolute;
  top: 0;
  left: -75%;
  width: 50%;
  height: 100%;
  background: rgba(255, 255, 255, 0.12);
  transform: skewX(-18deg);
  transition: left 0.5s;
}

.btn-login:hover::after {
  left: 130%;
}

.btn-login:hover {
  transform: translateY(-2px) scale(1.01);
  box-shadow: 0 8px 28px rgba(0, 180, 255, 0.50);
}

.btn-login:active {
  transform: translateY(0) scale(1);
}

/* Subtle grid overlay */
.login-bg {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(0, 212, 255, 0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0, 212, 255, 0.04) 1px, transparent 1px);
  background-size: 55px 55px;
  animation: gridDrift 25s linear infinite;
}

.login-grid {
  position: absolute;
  inset: 0;
  pointer-events: none;
}

@keyframes gridDrift {
  0% {
    background-position: 0 0;
  }

  100% {
    background-position: 55px 55px;
  }
}

/* Glow orbs behind the card */
.orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  pointer-events: none;
}

.orb-1 {
  width: 500px;
  height: 500px;
  background: radial-gradient(circle, rgba(0, 212, 255, 0.18), transparent 70%);
  top: -120px;
  left: -120px;
  animation: orbPulse 8s ease-in-out infinite alternate;
}

.orb-2 {
  width: 400px;
  height: 400px;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.18), transparent 70%);
  bottom: -100px;
  right: -100px;
  animation: orbPulse 10s ease-in-out infinite alternate-reverse;
}

@keyframes orbPulse {
  0% {
    transform: scale(1) translate(0, 0);
    opacity: .7;
  }

  100% {
    transform: scale(1.2) translate(30px, -20px);
    opacity: 1;
  }
}

/* Language toggle */
.lang-toggle {
  position: absolute;
  top: 20px;
  left: 20px;
  display: flex;
  gap: 6px;
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: 11px;
  padding: 4px;
}

.lang-btn {
  padding: 6px 14px;
  border: none;
  border-radius: 8px;
  background: transparent;
  color: var(--text-secondary);
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.25s;
  display: flex;
  align-items: center;
  gap: 5px;
}

.lang-btn.active {
  background: linear-gradient(135deg, var(--accent-cyan), #0085a8);
  color: #020818;
  box-shadow: 0 0 14px rgba(0, 212, 255, 0.45);
}

.lang-btn:hover:not(.active) {
  background: rgba(255, 255, 255, 0.08);
  color: var(--text-primary);
}

/* Login box */
.login-box {
  position: relative;
  z-index: 10;
  width: 440px;
  max-width: 95%;
  /* Frosted glass card */
  background: rgba(255, 255, 255, 0.065);
  border: 1px solid rgba(255, 255, 255, 0.14);
  backdrop-filter: blur(24px) saturate(160%);
  -webkit-backdrop-filter: blur(24px) saturate(160%);
  border-radius: 24px;
  padding: 42px 40px 38px;
  box-shadow:
    0 0 0 1px rgba(255, 255, 255, 0.04) inset,
    0 8px 40px rgba(0, 0, 0, 0.55),
    0 0 60px rgba(0, 212, 255, 0.08);
  animation: fadeInUp 0.7s cubic-bezier(0.23, 1, 0.32, 1) both;
  /* Subtle top-shine */
  overflow: hidden;
}

.login-box::before {
  content: '';
  position: absolute;
  top: 0;
  left: 15%;
  right: 15%;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.35), transparent);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px) scale(0.97);
  }

  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

/* Logo */
.login-logo {
  text-align: center;
  margin-bottom: 28px;
}

.login-logo img {
  display: block;
  margin: 0 auto 16px;
  width: 160px;
  height: 160px;
  object-fit: contain;
  filter: drop-shadow(0 0 18px rgba(0, 212, 255, 0.35));
}

.login-logo .logo-icon {
  width: 66px;
  height: 66px;
  background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));
  border-radius: 18px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: white;
  margin-bottom: 14px;
  box-shadow: 0 8px 28px rgba(0, 212, 255, 0.35);
}

.login-logo h1 {
  font-size: 30px;
  font-weight: 900;
  background: linear-gradient(135deg, var(--accent-cyan) 20%, #fff 80%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  letter-spacing: -0.5px;
}

.login-logo p {
  color: var(--text-secondary);
  font-size: 13px;
  margin-top: 5px;
}

/* Role tabs */
.login-role-tabs {
  display: flex;
  gap: 8px;
  margin-bottom: 28px;
  background: rgba(0, 0, 0, 0.25);
  border-radius: 12px;
  padding: 4px;
  border: 1px solid var(--glass-border);
}

.role-tab {
  flex: 1;
  padding: 10px 14px;
  border: none;
  border-radius: 9px;
  cursor: pointer;
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  font-weight: 700;
  background: transparent;
  color: var(--text-secondary);
  transition: all 0.25s;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.role-tab i {
  font-size: 15px;
}

.role-tab.active {
  background: linear-gradient(135deg, rgba(0, 212, 255, 0.22), rgba(124, 77, 255, 0.15));
  color: var(--accent-cyan);
  border: 1px solid rgba(0, 212, 255, 0.3);
  box-shadow: 0 0 14px rgba(0, 212, 255, 0.2);
}

.role-tab:hover:not(.active) {
  background: rgba(255, 255, 255, 0.07);
  color: var(--text-primary);
}

/* Form groups */
.form-group {
  margin-bottom: 18px;
  position: relative;
}

.form-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-secondary);
  margin-bottom: 8px;
  letter-spacing: 0.3px;
  text-transform: uppercase;
}

.input-wrap {
  position: relative;
}

.input-wrap i {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  font-size: 15px;
  pointer-events: none;
  transition: color 0.25s, text-shadow 0.25s;
}

.input-wrap input {
  width: 100%;
  padding: 13px 44px 13px 16px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 11px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 14px;
  transition: all 0.3s;
  outline: none;
  backdrop-filter: blur(6px);
}

.input-wrap input:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.06);
  box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.12), 0 0 15px rgba(0, 212, 255, 0.1);
}

.input-wrap input:focus~i {
  color: var(--accent-cyan);
  text-shadow: 0 0 8px rgba(0, 212, 255, 0.6);
}

.input-wrap input::placeholder {
  color: var(--text-muted);
}

/* Form extras */
.form-extras {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
  font-size: 13px;
}

.remember-me {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.remember-me input[type=checkbox] {
  width: 16px;
  height: 16px;
  accent-color: var(--accent-cyan);
  cursor: pointer;
}

.remember-me span {
  color: var(--text-secondary);
}

.forgot-link {
  color: var(--accent-cyan);
  text-decoration: none;
  font-weight: 600;
  transition: all 0.2s;
}

.forgot-link:hover {
  opacity: 0.75;
  text-shadow: 0 0 8px rgba(0, 212, 255, 0.5);
}

/* Login button */
.btn-login {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #00c8f0 0%, #0099cc 60%, #7c4dff 100%);
  border: none;
  border-radius: 12px;
  color: #020d1a;
  font-family: 'Cairo', sans-serif;
  font-size: 15px;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.3s;
  box-shadow: 0 4px 20px rgba(0, 212, 255, 0.35), 0 0 0 1px rgba(255, 255, 255, 0.1) inset;
  letter-spacing: 0.3px;
  position: relative;
  overflow: hidden;
}

.btn-login::after {
  content: '';
  position: absolute;
  top: -50%;
  left: -60%;
  width: 50%;
  height: 180%;
  background: rgba(255, 255, 255, 0.15);
  transform: skewX(-20deg);
  transition: left 0.5s;
}

.btn-login:hover::after {
  left: 130%;
}

.btn-login:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(0, 212, 255, 0.5), 0 0 20px rgba(124, 77, 255, 0.25);
}

.btn-login:active {
  transform: translateY(0);
}

/* =========================================================
   DASHBOARD — LAYOUT
   ========================================================= */
#dashboard-page {
  display: none;
}

.layout {
  display: flex;
  min-height: 100vh;
}

/* =========================================================
   SIDEBAR
   ========================================================= */
.sidebar {
  width: var(--sidebar-w);
  background: var(--bg-sidebar);
  border-left: 1px solid rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(24px) saturate(140%);
  -webkit-backdrop-filter: blur(24px) saturate(140%);
  display: flex;
  flex-direction: column;
  position: fixed;
  right: 0;
  top: 0;
  bottom: 0;
  z-index: 100;
  padding: 24px 0;
  box-shadow: -2px 0 40px rgba(0, 0, 0, 0.4);
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 24px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  margin-bottom: 20px;
}

.s-logo-icon {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  color: white;
  flex-shrink: 0;
  box-shadow: 0 0 14px rgba(34, 211, 238, 0.3);
}

.sidebar-logo span {
  font-size: 20px;
  font-weight: 900;
  color: #fff;
  letter-spacing: -0.3px;
}

.nav-section {
  padding: 0 14px;
  margin-bottom: 10px;
}

.nav-label {
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
  text-transform: uppercase;
  padding: 0 10px;
  margin-bottom: 8px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 14px;
  border-radius: 12px;
  cursor: pointer;
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 600;
  transition: all 0.2s ease;
  margin-bottom: 3px;
  white-space: nowrap;
  border: 1px solid transparent;
}

.nav-item i {
  font-size: 15px;
  width: 20px;
  text-align: center;
  flex-shrink: 0;
  opacity: 0.7;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.06);
  color: var(--text-primary);
  transform: translateX(-2px);
}

.nav-item:hover i {
  opacity: 1;
}

.nav-item.active {
  background: rgba(34, 211, 238, 0.08);
  color: var(--accent-cyan);
  border: 1px solid rgba(34, 211, 238, 0.15);
}

.nav-item.active i {
  color: var(--accent-cyan);
  opacity: 1;
}

.sidebar-bottom {
  margin-top: auto;
  padding: 16px 12px 0;
  border-top: 1px solid rgba(255, 255, 255, 0.07);
}

.user-card {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-purple), var(--accent-pink));
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
  box-shadow: 0 0 10px rgba(124, 77, 255, 0.4);
}

.user-info {
  min-width: 0;
}

.user-info .name {
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.user-info .role {
  font-size: 11px;
  color: var(--accent-cyan);
}

/* =========================================================
   LTR SUPPORT (English)
   ========================================================= */
[dir="ltr"] .sidebar {
  right: auto;
  left: 0;
  border-left: none;
  border-right: 1px solid rgba(255, 255, 255, 0.06);
}

[dir="ltr"] .main-content {
  margin-right: 0;
  margin-left: var(--sidebar-w);
}

[dir="ltr"] .student-sidebar {
  right: auto;
  left: 0;
  border-left: none;
  border-right: 1px solid rgba(255, 255, 255, 0.08);
}

[dir="ltr"] .student-main {
  margin-right: 0;
  margin-left: var(--sidebar-w);
}

[dir="ltr"] .nav-item:hover {
  transform: translateX(2px);
}

[dir="ltr"] .topbar {
  direction: ltr;
}

/* ── Fix 1: Stat Cards — prevent vertical stacking in LTR ── */
[dir="ltr"] .stat-card .corner-icon {
  left: auto;
  right: 16px;
}

/* ── Fix 2: Settings Dropdown — anchor to right in LTR ── */
[dir="ltr"] .student-settings-dropdown {
  left: auto;
  right: 0;
}

/* ── Fix 3: Table headers — align left in LTR ── */
[dir="ltr"] thead th {
  text-align: left;
}

/* ── Fix 4: Topbar subject filter — margin fix in LTR ── */
[dir="ltr"] .topbar-subject-filter {
  margin-right: 0;
  margin-left: 20px;
}

/* ── Fix 5: Input icon — switch side in LTR ── */
[dir="ltr"] .input-wrap i {
  right: auto;
  left: 14px;
}

[dir="ltr"] .input-wrap input {
  padding: 13px 16px 13px 44px;
}

/* =========================================================
   MAIN CONTENT
   ========================================================= */
.main-content {
  flex: 1;
  margin-right: var(--sidebar-w);
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

/* =========================================================
   TOPBAR
   ========================================================= */
.topbar {
  height: 64px;
  background: rgba(10, 15, 30, 0.75);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  position: sticky;
  top: 0;
  z-index: 50;
}

.topbar-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.page-title {
  font-size: 18px;
  font-weight: 800;
  color: #fff;
}

.live-badge {
  display: flex;
  align-items: center;
  gap: 6px;
  background: rgba(0, 230, 118, 0.1);
  border: 1px solid rgba(0, 230, 118, 0.25);
  color: var(--accent-green);
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 700;
  box-shadow: 0 0 10px rgba(0, 230, 118, 0.1) inset;
}

.live-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent-green);
  animation: pulse 1.5s infinite;
  box-shadow: 0 0 6px var(--accent-green);
}

@keyframes pulse {

  0%,
  100% {
    opacity: 1;
    transform: scale(1);
    box-shadow: 0 0 4px var(--accent-green);
  }

  50% {
    opacity: .5;
    transform: scale(0.8);
    box-shadow: 0 0 0px var(--accent-green);
  }
}

.topbar-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

/* =========================================================
   ACADEMIC DASHBOARD & SUBJECT DETAIL
   ========================================================= */
.academic-header {
  margin-bottom: 24px;
}

.academic-header h2 {
  font-size: 24px;
  font-weight: 900;
  background: linear-gradient(135deg, #fff, var(--accent-cyan));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.academic-header p {
  color: var(--text-secondary);
  font-size: 14px;
  margin-top: 4px;
}

.subject-header-glass {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(20px);
  border-radius: var(--radius);
  padding: 24px;
  margin-bottom: 24px;
}

.subject-header-main {
  display: flex;
  align-items: center;
  gap: 24px;
}

.back-btn {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  color: #fff;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.back-btn:hover {
  background: rgba(255, 255, 255, 0.1);
  border-color: var(--accent-cyan);
  color: var(--accent-cyan);
}

.subject-title-info {
  flex: 1;
}

.subject-title-info h1 {
  font-size: 26px;
  font-weight: 900;
  margin-bottom: 4px;
}

.subject-title-info p {
  color: var(--text-secondary);
  font-size: 14px;
}

.subject-header-stats {
  display: flex;
  gap: 40px;
  align-items: center;
}

.completion-circle {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.circular-chart {
  width: 50px;
  height: 50px;
}

.circle-bg {
  fill: none;
  stroke: rgba(255, 255, 255, 0.05);
  stroke-width: 3;
}

.circle {
  fill: none;
  stroke-width: 3;
  stroke-linecap: round;
  stroke: var(--accent-green);
  transition: stroke-dasharray 1s ease;
}

.percentage {
  fill: #fff;
  font-family: Cairo;
  font-size: 10px;
  text-anchor: middle;
  font-weight: 700;
}

.completion-circle span {
  font-size: 10px;
  color: var(--text-muted);
  font-weight: 700;
  text-transform: uppercase;
}

.time-tracker {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.time-tracker i {
  color: var(--accent-cyan);
  font-size: 18px;
  margin-bottom: 2px;
}

.time-val {
  font-size: 18px;
  font-weight: 900;
  color: #fff;
}

.time-tracker span {
  font-size: 10px;
  color: var(--text-muted);
  font-weight: 700;
  text-transform: uppercase;
}

.subject-content-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.subject-col-left,
.subject-col-right {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.weeks-grid-14 {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 10px;
  margin-bottom: 20px;
}

.week-item {
  height: 40px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-muted);
  transition: all 0.2s;
  position: relative;
}

.week-item.present {
  background: rgba(52, 211, 153, 0.15);
  border-color: var(--accent-green);
  color: var(--accent-green);
}

.week-item.absent {
  background: rgba(248, 113, 113, 0.15);
  border-color: var(--accent-red);
  color: var(--accent-red);
}

.week-item.cancelled {
  background: rgba(251, 146, 60, 0.15);
  border-color: var(--accent-orange);
  color: var(--accent-orange);
}

.attendance-smart-summary {
  display: flex;
  align-items: center;
  gap: 30px;
  padding-top: 15px;
  border-top: 1px solid var(--border);
}

.sum-item {
  display: flex;
  flex-direction: column;
}

.sum-item .val {
  font-size: 20px;
  font-weight: 900;
}

.sum-item .lbl {
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 700;
}

.sum-trend {
  margin-right: auto;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 800;
}

.sum-trend.up {
  background: rgba(52, 211, 153, 0.1);
  color: var(--accent-green);
}

.sum-trend.down {
  background: rgba(248, 113, 113, 0.1);
  color: var(--accent-red);
}

.grade-row {
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
  border-bottom: 1px solid var(--border-light);
  font-size: 13px;
  color: var(--text-secondary);
}

.grade-val {
  font-weight: 700;
  color: #fff;
}

.total-row {
  border-bottom: none;
  padding-top: 15px;
  margin-top: 5px;
  border-top: 2px solid var(--border);
}

.total-row span {
  font-weight: 900;
  color: #fff;
  font-size: 15px;
}

.total-row .grade-val {
  color: var(--accent-cyan);
  font-size: 18px;
}

.risk-predictor {
  margin-top: 20px;
  padding: 12px;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.03);
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  font-weight: 700;
}

.risk-predictor.at-risk {
  background: rgba(248, 113, 113, 0.1);
  color: var(--accent-red);
  border: 1px solid var(--accent-red);
  animation: pulseRed 2s infinite;
}

@keyframes pulseRed {
  0% {
    box-shadow: 0 0 0 0 rgba(248, 113, 113, 0.4);
  }

  70% {
    box-shadow: 0 0 0 10px rgba(248, 113, 113, 0);
  }

  100% {
    box-shadow: 0 0 0 0 rgba(248, 113, 113, 0);
  }
}

.materials-list,
.exams-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.material-item,
.exam-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--border);
  border-radius: 12px;
  transition: all 0.2s;
}

.material-item:hover,
.exam-item:hover {
  border-color: var(--accent-cyan);
  background: rgba(255, 255, 255, 0.06);
}

.mat-icon,
.ex-icon {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.05);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  color: var(--accent-cyan);
}

.mat-info,
.ex-info {
  flex: 1;
}

.mat-name,
.ex-name {
  font-size: 13px;
  font-weight: 700;
  margin-bottom: 2px;
}

.mat-meta,
.ex-meta {
  font-size: 11px;
  color: var(--text-muted);
}

.btn-mark-viewed {
  background: none;
  border: 1px solid var(--border);
  color: var(--text-muted);
  width: 28px;
  height: 28px;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-mark-viewed.viewed {
  background: var(--accent-green);
  border-color: var(--accent-green);
  color: #020d1a;
}

.material-progress-bar {
  height: 4px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 2px;
  margin-bottom: 15px;
  overflow: hidden;
}

.material-progress-bar .fill {
  height: 100%;
  background: var(--accent-cyan);
  transition: width 0.5s ease;
}

.material-progress-text {
  font-size: 14px;
  font-weight: 900;
  color: var(--accent-cyan);
}

.btn-exam-live {
  background: var(--accent-red);
  color: #fff;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 10px;
  font-weight: 800;
  animation: blink 1s infinite;
  border: none;
  cursor: pointer;
}

@keyframes blink {
  0% {
    opacity: 1;
  }

  50% {
    opacity: 0.5;
  }

  100% {
    opacity: 1;
  }
}

/* Theme Toggle */
.theme-toggle-btn {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  color: #fff;
  width: 36px;
  height: 36px;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.theme-toggle-btn:hover {
  border-color: var(--accent-cyan);
  color: var(--accent-cyan);
}

/* =========================================================
   LIGHT THEME — Google/Notion Clean Style
   ========================================================= */
body.light-theme {
  --bg-primary: #ffffff;
  --bg-secondary: #f7f8fa;
  --bg-card: #ffffff;
  --bg-sidebar: #ffffff;
  --bg-card-hover: #f7f8fa;
  --text-primary: #111827;
  --text-secondary: #6b7280;
  --text-muted: #9ca3af;
  --border: #e5e7eb;
  --border-light: #f3f4f6;
  --glass-bg: rgba(255, 255, 255, 0.9);
  --glass-border: #e5e7eb;
}

body.light-theme::before {
  background: #ffffffa1;
  animation: none;
}

body.light-theme::after {
  content: none;
}

/* ── Sidebar ── */
body.light-theme .sidebar {
  background: #f9fafb;
  border-left: none;
  border-right: 1px solid #e5e7eb;
  box-shadow: 1px 0 0 #e5e7eb;
}

body.light-theme .sidebar-logo span {
  color: #ffffff;
}

body.light-theme .nav-item {
  color: rgba(255, 255, 255, 0.945);
}

body.light-theme .nav-item:hover {
  background: rgb(255, 255, 255);
  color: #ffffff;
}

body.light-theme .nav-item.active {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.15);
  border-color: rgba(255, 255, 255, 0.537);
}

body.light-theme .nav-item.active i {
  color: #ffffff;
}

body.light-theme .nav-label {
  color: rgb(255, 255, 255);
}

body.light-theme .user-info .name {
  color: #ffffff;
}

body.light-theme .user-info .role {
  color: rgba(255, 255, 255, 0.7);
}

/* ── Cards ── */
body.light-theme .card {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
}

body.light-theme .card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  border-color: #d1d5db;
}

body.light-theme .card-header {
  background: #f9fafb;
  border-bottom-color: #e5e7eb;
}

body.light-theme .card-title {
  color: #111827;
}

body.light-theme .subject-header-glass {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
}

/* ── Tables ── */
body.light-theme thead th {
  background: #f9fafb;
  color: #6b7280;
  border-bottom-color: #e5e7eb;
}

body.light-theme tbody td {
  color: #374151;
  border-bottom-color: #f3f4f6;
}

body.light-theme tbody tr:hover td {
  background: #f9fafb;
  color: #111827;
}

/* ── Session bar ── */
body.light-theme .session-control-bar {
  background: #f9fafb;
  border-color: #000000;
}

body.light-theme .session-status {
  color: #6b7280;
}

/* ── Absence list ── */
body.light-theme .absence-item {
  background: #f9fafb;
  border-color: #e5e7eb;
}

body.light-theme .absence-item:hover {
  background: #fff1f2;
  border-color: #fecaca;
}

body.light-theme .absence-name {
  color: #111827;
}

/* ── Inputs & Filters ── */
body.light-theme .filter-input,
body.light-theme .filter-select,
body.light-theme .search-bar {
  background: #ffffff;
  border-color: #e5e7eb;
  color: #111827;
}

body.light-theme .filter-input:focus,
body.light-theme .filter-select:focus,
body.light-theme .search-bar:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
  background: #ffffff;
}

body.light-theme .topbar-subject-filter select {
  background: #f3f4f6;
  border-color: #e5e7eb;
  color: #111827;
}

/* ── Settings Dropdown ── */
body.light-theme .student-settings-dropdown {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
}

body.light-theme .ssd-item {
  color: #374151;
}

body.light-theme .ssd-item:hover {
  background: #f3f4f6;
  color: #111827;
}

body.light-theme .ssd-item i {
  color: #2563eb;
}

body.light-theme .ssd-divider {
  background: #e5e7eb;
}

body.light-theme .ssd-logout:hover {
  background: #fff1f2;
  color: #dc2626;
}

body.light-theme .ssd-logout:hover i {
  color: #dc2626;
}

/* ── Badges & Buttons ── */
body.light-theme .btn-secondary {
  background: #f3f4f6;
  color: #374151;
  border-color: #e5e7eb;
}

body.light-theme .btn-secondary:hover {
  background: #e5e7eb;
}

body.light-theme .live-badge {
  background: rgba(16, 185, 129, 0.1);
  border-color: rgba(16, 185, 129, 0.3);
}

/* ── Page background ── */
body.light-theme .page {
  background: transparent;
}

body.light-theme .main-content {
  background: #f9fafb;
}

/* ── LTR sidebar fix in light ── */
body.light-theme[dir="ltr"] .sidebar,
[dir="ltr"] body.light-theme .sidebar {
  border-right: none;
  border-left: 1px solid #e5e7eb;
}

/* Doctor Topbar Filter */
.topbar-subject-filter {
  margin-right: 20px;
}

.topbar-subject-filter select {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  color: #fff;
  padding: 6px 14px;
  border-radius: 10px;
  font-family: Cairo;
  font-size: 13px;
  font-weight: 700;
  outline: none;
  cursor: pointer;
}

.topbar-subject-filter select:focus {
  border-color: var(--accent-cyan);
  box-shadow: 0 0 10px rgba(34, 211, 238, 0.2);
}

/* Skeleton Loader */
.skeleton-loader {
  width: 100%;
  height: 60px;
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.03) 25%, rgba(255, 255, 255, 0.06) 50%, rgba(255, 255, 255, 0.03) 75%);
  background-size: 200% 100%;
  animation: skeletonLoading 1.5s infinite;
  border-radius: 12px;
  margin-bottom: 10px;
}

.skeleton-item {
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.03) 25%, rgba(255, 255, 255, 0.06) 50%, rgba(255, 255, 255, 0.03) 75%);
  background-size: 200% 100%;
  animation: skeletonLoading 1.5s infinite;
  border-radius: 6px;
}

.skeleton-line {
  height: 12px;
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.03) 25%, rgba(255, 255, 255, 0.06) 50%, rgba(255, 255, 255, 0.03) 75%);
  background-size: 200% 100%;
  animation: skeletonLoading 1.5s infinite;
  border-radius: 4px;
  margin-bottom: 8px;
}

.skeleton-icon {
  width: 36px;
  height: 36px;
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.03) 25%, rgba(255, 255, 255, 0.06) 50%, rgba(255, 255, 255, 0.03) 75%);
  background-size: 200% 100%;
  animation: skeletonLoading 1.5s infinite;
  border-radius: 8px;
}

.skeleton-btn {
  width: 28px;
  height: 28px;
  background: linear-gradient(90deg, rgba(255, 255, 255, 0.03) 25%, rgba(255, 255, 255, 0.06) 50%, rgba(255, 255, 255, 0.03) 75%);
  background-size: 200% 100%;
  animation: skeletonLoading 1.5s infinite;
  border-radius: 50%;
  border: none;
}

@keyframes skeletonLoading {
  0% {
    background-position: 200% 0;
  }

  100% {
    background-position: -200% 0;
  }
}

/* Bulk Actions */
.bulk-actions {
  display: flex;
  gap: 10px;
  margin-bottom: 15px;
}

/* Grade Inline Inputs */
.grade-input {
  width: 60px;
  padding: 5px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border);
  border-radius: 6px;
  color: #fff;
  text-align: center;
  font-family: Cairo;
}

/* Performance Chart */
.performance-chart-container {
  height: 200px;
  margin-top: 20px;
}

/* Student Settings Dropdown */
.student-settings-dropdown {
  display: none;
  position: absolute;
  top: calc(100% + 8px);
  left: 0;
  min-width: 200px;
  background: rgba(15, 20, 40, 0.95);
  border: 1px solid rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(24px) saturate(160%);
  -webkit-backdrop-filter: blur(24px) saturate(160%);
  border-radius: 14px;
  padding: 8px 0;
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.5), 0 0 20px rgba(0, 212, 255, 0.06);
  z-index: 9999;
  animation: ssdFadeIn 0.2s ease;
}

.student-settings-dropdown.open {
  display: block;
}

@keyframes ssdFadeIn {
  from {
    opacity: 0;
    transform: translateY(-6px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.ssd-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 16px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.15s;
  white-space: nowrap;
}

.ssd-item:hover {
  background: rgba(255, 255, 255, 0.06);
  color: var(--text-primary);
}

.ssd-item i {
  width: 18px;
  text-align: center;
  font-size: 14px;
  color: var(--accent-cyan);
}

.ssd-divider {
  height: 1px;
  background: rgba(255, 255, 255, 0.08);
  margin: 4px 0;
}

.ssd-logout:hover {
  background: rgba(248, 113, 113, 0.1);
  color: var(--accent-red);
}

.ssd-logout:hover i {
  color: var(--accent-red);
}

body.light-theme .student-settings-dropdown {
  background: rgba(255, 255, 255, 0.97);
  border-color: #e2e8f0;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
}

body.light-theme .ssd-item:hover {
  background: #f7fafc;
}

/* =========================================================
   UTILITIES
   ========================================================= */
.btn-action {
  padding: 7px 16px;
  border-radius: 9px;
  border: none;
  font-family: 'Cairo', sans-serif;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.25s;
  display: flex;
  align-items: center;
  gap: 6px;
  position: relative;
  overflow: hidden;
}

.btn-primary {
  background: linear-gradient(135deg, var(--accent-cyan), #0095bb);
  color: #020d1a;
  box-shadow: 0 0 14px rgba(0, 212, 255, 0.3);
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 20px rgba(0, 212, 255, 0.5);
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.07);
  color: var(--text-primary);
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(6px);
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.12);
  transform: translateY(-1px);
  border-color: rgba(255, 255, 255, 0.18);
}

.btn-action:active {
  transform: translateY(0) !important;
}

/* =========================================================
   PAGES
   ========================================================= */
.page {
  display: none;
  padding: 24px 28px;
}

.page.active {
  display: block;
  animation: fadeInPage 0.35s ease;
}

@keyframes fadeInPage {
  from {
    opacity: 0;
    transform: translateY(8px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* =========================================================
   STAT CARDS
   ========================================================= */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 20px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-radius: var(--radius);
  padding: 22px 24px;
  position: relative;
  overflow: hidden;
  transition: all 0.25s ease;
}

.stat-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
}

.stat-card:hover {
  transform: translateY(-3px);
  background: rgba(255, 255, 255, 0.07);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.35);
}

.stat-card .corner-icon {
  position: absolute;
  top: 16px;
  left: 16px;
  width: 36px;
  height: 36px;
  border-radius: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
}

.stat-card .value {
  font-size: 36px;
  font-weight: 900;
  line-height: 1;
  margin-bottom: 6px;
}

.stat-card .label {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-secondary);
}

.stat-cyan .corner-icon {
  background: rgba(0, 212, 255, 0.12);
  color: var(--accent-cyan);
}

.stat-cyan .value {
  color: var(--accent-cyan);
  text-shadow: 0 0 20px rgba(0, 212, 255, 0.4);
}

.stat-cyan {
  border-color: rgba(0, 212, 255, 0.15);
}

.stat-red .corner-icon {
  background: rgba(255, 68, 68, 0.12);
  color: var(--accent-red);
}

.stat-red .value {
  color: var(--accent-red);
  text-shadow: 0 0 20px rgba(255, 68, 68, 0.3);
}

.stat-red {
  border-color: rgba(255, 68, 68, 0.15);
}

.stat-card.stat-cyan {
  border-color: rgba(0, 212, 255, 0.25);
  box-shadow: 0 0 0 1px rgba(0, 212, 255, 0.08) inset;
}

.stat-card.stat-cyan .corner-icon {
  color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.10);
}

.stat-card.stat-cyan:hover {
  box-shadow: 0 0 24px rgba(0, 212, 255, 0.18);
  border-color: rgba(0, 212, 255, 0.4);
}

.stat-green .corner-icon {
  background: rgba(0, 230, 118, 0.12);
  color: var(--accent-green);
}

.stat-green .value {
  color: var(--accent-green);
  text-shadow: 0 0 20px rgba(0, 230, 118, 0.35);
}

.stat-green {
  border-color: rgba(0, 230, 118, 0.15);
}

.stat-purple .corner-icon {
  background: rgba(124, 77, 255, 0.12);
  color: var(--accent-purple);
}

.stat-purple .value {
  color: var(--accent-purple);
  text-shadow: 0 0 20px rgba(124, 77, 255, 0.35);
}

.stat-purple {
  border-color: rgba(124, 77, 255, 0.15);
}

.stat-orange .corner-icon {
  background: rgba(255, 152, 0, 0.12);
  color: var(--accent-orange);
}

.stat-orange .value {
  color: var(--accent-orange);
}

.stat-orange {
  border-color: rgba(255, 152, 0, 0.15);
}

/* =========================================================
   GLASS CARDS
   ========================================================= */
.card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: 0 2px 16px rgba(0, 0, 0, 0.2);
  transition: all 0.25s ease;
}

.card:hover {
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.3);
  border-color: rgba(255, 255, 255, 0.08);
}

.card-header {
  padding: 18px 22px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(255, 255, 255, 0.02);
}

.card-title {
  font-size: 14px;
  font-weight: 800;
  color: var(--text-primary);
}

.card-body {
  padding: 20px 22px;
}

/* =========================================================
   GRIDS
   ========================================================= */
.charts-grid {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 16px;
  margin-bottom: 20px;
}

.bottom-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 16px;
  margin-bottom: 20px;
}

.mini-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin-bottom: 20px;
}

/* =========================================================
   ABSENCE LIST
   ========================================================= */
.absence-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.absence-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.07);
  transition: all 0.2s;
}

.absence-item:hover {
  background: rgba(255, 68, 68, 0.06);
  border-color: rgba(255, 68, 68, 0.2);
}

.absence-name {
  font-size: 13px;
  font-weight: 700;
}

.badge-send {
  padding: 4px 12px;
  border-radius: 7px;
  background: rgba(0, 212, 255, 0.1);
  color: var(--accent-cyan);
  border: 1px solid rgba(0, 212, 255, 0.2);
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.25s;
  font-family: 'Cairo', sans-serif;
}

.badge-send:hover {
  background: rgba(0, 212, 255, 0.22);
  box-shadow: 0 0 10px rgba(0, 212, 255, 0.25);
  transform: scale(1.05);
}

/* =========================================================
   TABLES
   ========================================================= */
.table-wrap {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

thead th {
  padding: 10px 14px;
  text-align: right;
  font-size: 11px;
  font-weight: 700;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
  background: rgba(255, 255, 255, 0.02);
}

tbody td {
  padding: 11px 14px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  color: var(--text-secondary);
  transition: background 0.15s, color 0.15s;
}

tbody tr:last-child td {
  border-bottom: none;
}

tbody tr:hover td {
  background: rgba(255, 255, 255, 0.05);
  color: var(--text-primary);
}

.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 10px;
  border-radius: 7px;
  font-size: 11px;
  font-weight: 700;
}

.status-present {
  background: rgba(0, 230, 118, 0.12);
  color: var(--accent-green);
  border: 1px solid rgba(0, 230, 118, 0.2);
}

.status-late {
  background: rgba(255, 152, 0, 0.12);
  color: var(--accent-orange);
  border: 1px solid rgba(255, 152, 0, 0.2);
}

.status-absent {
  background: rgba(255, 68, 68, 0.12);
  color: var(--accent-red);
  border: 1px solid rgba(255, 68, 68, 0.2);
}

.status-cyan {
  background: rgba(0, 212, 255, 0.12);
  color: var(--accent-cyan);
  border: 1px solid rgba(0, 212, 255, 0.2);
}

/* =========================================================
   FILTER BAR & INPUTS
   ========================================================= */
.filter-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.filter-input,
.filter-select {
  padding: 9px 14px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  outline: none;
  transition: all 0.25s;
  backdrop-filter: blur(8px);
}

.filter-input {
  flex: 1;
  min-width: 200px;
}

.filter-input:focus,
.filter-select:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.07);
  box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.12);
}

.filter-select option {
  background: #0d1435;
  color: var(--text-primary);
}

/* =========================================================
   SEARCH BAR
   ========================================================= */
.search-bar {
  width: 100%;
  padding: 12px 18px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 14px;
  outline: none;
  margin-bottom: 20px;
  transition: all 0.25s;
  backdrop-filter: blur(8px);
}

.search-bar:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.07);
  box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.1), 0 0 20px rgba(0, 212, 255, 0.08);
}

/* =========================================================
   REPORT SETTINGS
   ========================================================= */
.report-settings {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(14px);
  border-radius: var(--radius);
  padding: 20px;
  margin-bottom: 20px;
}

.report-settings h3 {
  font-size: 14px;
  font-weight: 800;
  margin-bottom: 16px;
}

.settings-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.report-preview {
  margin-bottom: 20px;
}

.preview-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin-bottom: 16px;
}

/* =========================================================
   NOTIFICATION LAYOUT
   ========================================================= */
.notif-layout {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 20px;
}

.absent-students-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.absent-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 16px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.09);
  border-radius: 11px;
  cursor: pointer;
  transition: all 0.2s;
}

.absent-card:hover {
  border-color: rgba(0, 212, 255, 0.25);
  background: rgba(0, 212, 255, 0.05);
}

.absent-card.selected {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.08);
  box-shadow: 0 0 12px rgba(0, 212, 255, 0.12) inset;
}

.absent-card input[type=checkbox] {
  accent-color: var(--accent-cyan);
  width: 16px;
  height: 16px;
  cursor: pointer;
}

.absent-count {
  font-size: 18px;
  font-weight: 900;
  color: var(--accent-red);
  width: 32px;
  text-align: center;
}

.absent-name {
  font-size: 13px;
  font-weight: 700;
  flex: 1;
}

.msg-preview {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(14px);
  border-radius: var(--radius);
  padding: 20px;
}

.msg-preview h3 {
  font-size: 14px;
  font-weight: 800;
  margin-bottom: 16px;
}

.msg-subject,
.msg-body {
  width: 100%;
  padding: 10px 14px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 9px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  outline: none;
  transition: all 0.25s;
}

.msg-subject {
  margin-bottom: 12px;
}

.msg-body {
  height: 180px;
  resize: none;
  line-height: 1.8;
}

.msg-subject:focus,
.msg-body:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.06);
  box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.12);
}

/* =========================================================
   SCHEDULE (Week grid)
   ========================================================= */
.week-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 12px;
}

.day-col {}

.day-header {
  background: rgba(0, 212, 255, 0.08);
  border: 1px solid rgba(0, 212, 255, 0.18);
  border-radius: 10px;
  padding: 12px;
  text-align: center;
  font-size: 14px;
  font-weight: 800;
  margin-bottom: 10px;
  color: var(--accent-cyan);
  text-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
}

.lecture-card {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.09);
  border-radius: 11px;
  padding: 14px;
  margin-bottom: 10px;
  transition: all 0.25s;
  cursor: pointer;
}

.lecture-card:hover {
  border-color: rgba(0, 212, 255, 0.3);
  background: rgba(0, 212, 255, 0.06);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
}

.lecture-name {
  font-size: 13px;
  font-weight: 800;
  margin-bottom: 10px;
}

.attend-rate {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 10px;
  border-radius: 7px;
  font-size: 11px;
  font-weight: 700;
}

.rate-high {
  background: rgba(0, 230, 118, 0.12);
  color: var(--accent-green);
  border: 1px solid rgba(0, 230, 118, 0.2);
}

.rate-mid {
  background: rgba(255, 152, 0, 0.12);
  color: var(--accent-orange);
  border: 1px solid rgba(255, 152, 0, 0.2);
}

.rate-low {
  background: rgba(255, 68, 68, 0.12);
  color: var(--accent-red);
  border: 1px solid rgba(255, 68, 68, 0.2);
}

/* =========================================================
   STUDENT DASHBOARD
   ========================================================= */
#student-page {
  display: none;
}

.student-layout {
  display: flex;
  min-height: 100vh;
}

.student-sidebar {
  width: var(--sidebar-w);
  background: rgba(8, 12, 31, 0.75);
  border-left: 1px solid rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  position: fixed;
  right: 0;
  top: 0;
  bottom: 0;
  z-index: 100;
  padding: 20px 0;
  display: flex;
  flex-direction: column;
  box-shadow: -4px 0 30px rgba(0, 0, 0, 0.35);
}

.student-sidebar .nav-item.active {
  background: linear-gradient(135deg, rgba(0, 230, 118, 0.14), rgba(0, 212, 255, 0.06));
  color: var(--accent-green);
  border: 1px solid rgba(0, 230, 118, 0.22);
}

.student-main {
  flex: 1;
  margin-right: var(--sidebar-w);
}

.student-topbar {
  height: 60px;
  background: rgba(8, 12, 31, 0.65);
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
  backdrop-filter: blur(16px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 28px;
  position: sticky;
  top: 0;
  z-index: 50;
  box-shadow: 0 2px 20px rgba(0, 0, 0, 0.25);
}

.profile-circle {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-green), var(--accent-cyan));
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 700;
  color: #020d1a;
  cursor: pointer;
  box-shadow: 0 0 12px rgba(0, 230, 118, 0.4);
  transition: all 0.2s;
}

.profile-circle:hover {
  transform: scale(1.07);
  box-shadow: 0 0 18px rgba(0, 230, 118, 0.6);
}

.student-page {
  display: none;
  padding: 24px 28px;
}

.student-page.active {
  display: block;
  animation: fadeInPage 0.35s ease;
}

/* Profile banner */
.profile-banner {
  background: linear-gradient(135deg, rgba(0, 230, 118, 0.1), rgba(0, 212, 255, 0.06));
  border: 1px solid rgba(0, 230, 118, 0.18);
  border-radius: 18px;
  padding: 24px 28px;
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 24px;
  backdrop-filter: blur(12px);
  box-shadow: 0 0 30px rgba(0, 230, 118, 0.07) inset;
}

.profile-avatar-lg {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-green), var(--accent-cyan));
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  font-weight: 900;
  color: #020d1a;
  flex-shrink: 0;
  box-shadow: 0 0 20px rgba(0, 230, 118, 0.4);
}

.profile-info h2 {
  font-size: 20px;
  font-weight: 900;
}

.profile-info p {
  color: var(--text-secondary);
  font-size: 13px;
  margin-top: 4px;
}

.profile-stats {
  margin-right: auto;
  display: flex;
  gap: 28px;
}

.profile-stat {
  text-align: center;
}

.profile-stat .val {
  font-size: 22px;
  font-weight: 900;
}

.profile-stat .lbl {
  font-size: 11px;
  color: var(--text-secondary);
  margin-top: 2px;
}

/* Subject cards */
.subjects-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin-bottom: 20px;
}

.subject-card {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 13px;
  padding: 18px;
  transition: all 0.25s;
  backdrop-filter: blur(10px);
}

.subject-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
  background: rgba(255, 255, 255, 0.09);
  border-color: rgba(0, 212, 255, 0.2);
}

.subject-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 16px;
}

.subject-name {
  font-size: 14px;
  font-weight: 800;
}

.subject-doctor {
  font-size: 11px;
  color: var(--text-muted);
  margin-top: 3px;
}

.subject-rate {
  font-size: 22px;
  font-weight: 900;
}

/* Progress bars */
.progress-bar {
  height: 6px;
  border-radius: 3px;
  background: rgba(255, 255, 255, 0.07);
  overflow: hidden;
  margin-bottom: 10px;
}

.progress-fill {
  height: 100%;
  border-radius: 3px;
  transition: width 0.8s ease;
}

.fill-green {
  background: linear-gradient(90deg, var(--accent-green), #00bfa5);
  box-shadow: 0 0 8px rgba(0, 230, 118, 0.4);
}

.fill-orange {
  background: linear-gradient(90deg, var(--accent-orange), #ffb300);
  box-shadow: 0 0 8px rgba(255, 152, 0, 0.35);
}

.fill-red {
  background: linear-gradient(90deg, var(--accent-red), #e53935);
  box-shadow: 0 0 8px rgba(255, 68, 68, 0.35);
}

.subject-detail {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  color: var(--text-muted);
}

/* Log list */
.log-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.log-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 12px 16px;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.07);
  transition: all 0.2s;
}

.log-item:hover {
  background: rgba(255, 255, 255, 0.07);
  border-color: rgba(255, 255, 255, 0.12);
}

.log-date {
  font-size: 12px;
  color: var(--text-muted);
  width: 90px;
}

.log-subject {
  font-size: 13px;
  font-weight: 700;
  flex: 1;
}

/* AI card glow */
.ai-card {
  border-color: rgba(0, 212, 255, 0.25) !important;
  box-shadow: 0 0 20px rgba(0, 212, 255, 0.07) inset, 0 4px 20px rgba(0, 0, 0, 0.3) !important;
}

/* =========================================================
   RESPONSIVE
   ========================================================= */
@media (max-width: 1100px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .charts-grid {
    grid-template-columns: 1fr;
  }

  .subjects-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: 1fr 1fr;
  }

  .notif-layout {
    grid-template-columns: 1fr;
  }

  .bottom-grid {
    grid-template-columns: 1fr;
  }

  .week-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .preview-stats {
    grid-template-columns: repeat(2, 1fr);
  }

  .settings-grid {
    grid-template-columns: 1fr;
  }

  .login-box {
    padding: 30px 24px;
  }
}

@media (max-width: 480px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }

  .subjects-grid {
    grid-template-columns: 1fr;
  }

  .week-grid {
    grid-template-columns: 1fr;
  }

  :root {
    --sidebar-w: 200px;
  }
}

/* =========================================================
   SESSION CONTROL BAR
   ========================================================= */
.session-control-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 16px 20px;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: var(--radius);
  margin-bottom: 18px;
  backdrop-filter: blur(10px);
  flex-wrap: wrap;
}

.session-info {
  display: flex;
  align-items: center;
  gap: 16px;
}

.session-status {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 700;
  color: var(--text-secondary);
}

.session-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

/* =========================================================
   LAST SCANNED CARD
   ========================================================= */
.last-scanned-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 20px;
  background: rgba(0, 230, 118, 0.08);
  border: 1px solid rgba(0, 230, 118, 0.25);
  border-radius: var(--radius);
  margin-bottom: 18px;
  animation: scanPulse 0.5s ease;
}

.scan-success-icon {
  color: var(--accent-green);
  font-size: 24px;
  animation: scanBounce 0.5s ease;
}

@keyframes scanPulse {
  0% {
    transform: scale(0.95);
    opacity: 0;
  }

  50% {
    transform: scale(1.02);
  }

  100% {
    transform: scale(1);
    opacity: 1;
  }
}

@keyframes scanBounce {

  0%,
  100% {
    transform: scale(1);
  }

  50% {
    transform: scale(1.3);
  }
}

/* =========================================================
   GRADES TABLE
   ========================================================= */
#page-grades input[type="number"],
#page-grades .grade-input {
  width: 60px;
  padding: 6px 8px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 6px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 13px;
  text-align: center;
  outline: none;
  transition: all 0.25s;
}

#page-grades input[type="number"]:focus,
#page-grades .grade-input:focus {
  border-color: var(--accent-cyan);
  box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.15);
}

.grade-total {
  font-weight: 900;
  font-size: 15px;
  color: var(--accent-cyan);
}

/* =========================================================
   TOAST ANIMATION (moved from inline)
   ========================================================= */
@keyframes slideInLeft {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }

  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* =========================================================
   NFC ACTIVE INDICATOR
   ========================================================= */
.nfc-reading .live-dot {
  background: var(--accent-green);
  box-shadow: 0 0 8px var(--accent-green);
}

/* =========================================================
   BONUS/MINUS BUTTONS
   ========================================================= */
.points-btn {
  width: 26px;
  height: 26px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 900;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.points-btn.plus {
  background: rgba(0, 230, 118, 0.12);
  color: var(--accent-green);
}

.points-btn.plus:hover {
  background: rgba(0, 230, 118, 0.25);
}

.points-btn.minus {
  background: rgba(255, 68, 68, 0.12);
  color: var(--accent-red);
}

.points-btn.minus:hover {
  background: rgba(255, 68, 68, 0.25);
}

.points-display {
  font-weight: 700;
  font-size: 13px;
  min-width: 30px;
  text-align: center;
}

/* =========================================================
   RESPONSIVE: SESSION BAR
   ========================================================= */
@media (max-width: 768px) {
  .session-control-bar {
    flex-direction: column;
    align-items: stretch;
  }

  .session-actions {
    justify-content: center;
  }
}

/* =========================================================
   PULSE HIGHLIGHT — Session bar attention animation
   Used by Req #4: Doctor login → attendance registration prompt
   ========================================================= */
@keyframes pulseHighlight {
  0% {
    box-shadow: 0 0 0 0 rgba(34, 211, 238, 0);
    border-color: var(--glass-border);
  }

  25% {
    box-shadow: 0 0 20px 4px rgba(34, 211, 238, 0.3);
    border-color: var(--accent-cyan);
  }

  50% {
    box-shadow: 0 0 0 0 rgba(34, 211, 238, 0);
    border-color: var(--glass-border);
  }

  75% {
    box-shadow: 0 0 20px 4px rgba(34, 211, 238, 0.3);
    border-color: var(--accent-cyan);
  }

  100% {
    box-shadow: 0 0 0 0 rgba(34, 211, 238, 0);
    border-color: var(--glass-border);
  }
}

/* =========================================================
   FORGET PASSWORD MODAL
   ========================================================= */
.forgot-modal-card {
  background: rgba(10, 15, 30, 0.94);
  border: 1px solid rgba(34, 211, 238, 0.18);
  backdrop-filter: blur(28px) saturate(160%);
  -webkit-backdrop-filter: blur(28px) saturate(160%);
  border-radius: 22px;
  padding: 36px 32px;
  width: 480px;
  max-width: 95vw;
  max-height: 90vh;
  overflow-y: auto;
  direction: rtl;
  box-shadow:
    0 0 0 1px rgba(255, 255, 255, 0.05) inset,
    0 20px 60px rgba(0, 0, 0, 0.7),
    0 0 40px rgba(0, 100, 255, 0.06);
  position: relative;
  animation: fadeInUp 0.4s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.forgot-close-btn {
  position: absolute;
  top: 14px;
  left: 14px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.1);
  background: rgba(255, 255, 255, 0.05);
  color: var(--text-secondary);
  font-size: 13px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  z-index: 10;
}

.forgot-close-btn:hover {
  background: rgba(248, 113, 113, 0.15);
  border-color: var(--accent-red);
  color: var(--accent-red);
}

.forgot-icon-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  border: 2px solid;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 14px;
}

.forgot-title {
  font-size: 20px;
  font-weight: 900;
  color: var(--text-primary);
  margin-bottom: 6px;
}

.forgot-subtitle {
  font-size: 13px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.forgot-label {
  font-size: 11px;
  font-weight: 700;
  color: var(--text-secondary);
  display: block;
  margin-bottom: 7px;
  text-transform: uppercase;
  letter-spacing: 0.4px;
}

.forgot-input-wrap {
  position: relative;
}

.forgot-input-wrap i {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  font-size: 14px;
  pointer-events: none;
  transition: color 0.25s;
}

.forgot-input {
  width: 100%;
  padding: 12px 42px 12px 16px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 10px;
  color: var(--text-primary);
  font-family: 'Cairo', sans-serif;
  font-size: 14px;
  box-sizing: border-box;
  outline: none;
  transition: all 0.3s;
}

.forgot-input:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.06);
  box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.12);
}

.forgot-input:focus~i {
  color: var(--accent-cyan);
}

.forgot-input::placeholder {
  color: var(--text-muted);
}

.forgot-btn-primary {
  width: 100%;
  padding: 13px;
  background: linear-gradient(135deg, var(--accent-cyan), #0085a8);
  border: none;
  border-radius: 11px;
  color: #020d1a;
  font-family: 'Cairo', sans-serif;
  font-size: 14px;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.25s;
  box-shadow: 0 0 14px rgba(0, 212, 255, 0.25);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.forgot-btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 24px rgba(0, 212, 255, 0.4);
}

.forgot-btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

/* Step visibility */
.forgot-step {
  display: none;
}

.forgot-step.active {
  display: block;
  animation: fadeInUp 0.4s ease both;
}

/* ── OTP Method Selector ── */
.otp-method-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}

.otp-method-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1.5px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 14px 8px;
  text-align: center;
  cursor: pointer;
  transition: all 0.25s;
  position: relative;
}

.otp-method-card:hover {
  background: rgba(255, 255, 255, 0.08);
  border-color: rgba(255, 255, 255, 0.18);
}

.otp-method-card.selected {
  background: rgba(34, 211, 238, 0.08);
  border-color: rgba(34, 211, 238, 0.35);
  box-shadow: 0 0 12px rgba(34, 211, 238, 0.12);
}

.otp-method-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 8px;
  font-size: 18px;
}

.otp-method-name {
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 2px;
}

.otp-method-desc {
  font-size: 16px;
}

/* ── OTP Input Boxes ── */
.otp-input-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin: 20px 0;
  direction: ltr;
}

.otp-box {
  width: 50px;
  height: 58px;
  border-radius: 12px;
  border: 2px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.05);
  color: var(--text-primary);
  font-family: 'Cairo', monospace;
  font-size: 24px;
  font-weight: 900;
  text-align: center;
  outline: none;
  transition: all 0.25s;
  caret-color: var(--accent-cyan);
}

.otp-box:focus {
  border-color: var(--accent-cyan);
  background: rgba(0, 212, 255, 0.06);
  box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.15), 0 0 12px rgba(0, 212, 255, 0.1);
  transform: scale(1.05);
}

.otp-box.filled {
  border-color: var(--accent-green);
  background: rgba(52, 211, 153, 0.08);
}

.otp-box.error {
  border-color: var(--accent-red);
  background: rgba(248, 113, 113, 0.08);
  animation: shake 0.4s ease;
}

.otp-separator {
  color: var(--text-muted);
  font-size: 20px;
  font-weight: 900;
  margin: 0 2px;
}

@keyframes shake {

  0%,
  100% {
    transform: translateX(0);
  }

  20% {
    transform: translateX(-6px);
  }

  40% {
    transform: translateX(6px);
  }

  60% {
    transform: translateX(-4px);
  }

  80% {
    transform: translateX(4px);
  }
}

/* ── Responsive ── */
@media (max-width: 500px) {
  .forgot-modal-card {
    padding: 28px 20px;
    border-radius: 18px;
  }

  .otp-box {
    width: 42px;
    height: 50px;
    font-size: 20px;
  }

  .otp-method-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
  }
}

/* =========================================================
   14-WEEK ATTENDANCE TRACKER — Student Dashboard
   ========================================================= */
.weekly-tracker-section {
  margin-top: 24px;
}

.weekly-tracker-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
  flex-wrap: wrap;
  gap: 12px;
}

.weekly-tracker-header h3 {
  font-size: 15px;
  font-weight: 800;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 8px;
}

.weekly-tracker-header h3 i {
  color: var(--accent-cyan);
  font-size: 16px;
}

.weekly-tracker-legend {
  display: flex;
  gap: 14px;
  flex-wrap: wrap;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 11px;
  font-weight: 600;
  color: var(--text-secondary);
}

.legend-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}

.legend-dot.legend-present {
  background: var(--accent-green);
  box-shadow: 0 0 6px rgba(52, 211, 153, 0.5);
}

.legend-dot.legend-absent {
  background: var(--accent-red);
  box-shadow: 0 0 6px rgba(248, 113, 113, 0.5);
}

.legend-dot.legend-cancelled {
  background: #64748b;
  box-shadow: 0 0 6px rgba(100, 116, 139, 0.4);
}

.legend-dot.legend-empty {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.15);
}

/* Subject Attendance Card */
.week-subject-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 14px;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.week-subject-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 10%;
  right: 10%;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.12), transparent);
}

.week-subject-card:hover {
  background: rgba(255, 255, 255, 0.06);
  border-color: rgba(34, 211, 238, 0.15);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
}

.week-subject-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
  flex-wrap: wrap;
  gap: 8px;
}

.week-subject-title .subject-name-label {
  font-size: 14px;
  font-weight: 800;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 8px;
}

.week-subject-title .subject-name-label i {
  color: var(--accent-cyan);
  font-size: 14px;
}

.week-subject-title .subject-stats-mini {
  display: flex;
  gap: 12px;
  font-size: 11px;
  font-weight: 700;
}

.subject-stats-mini .stat-present {
  color: var(--accent-green);
}

.subject-stats-mini .stat-absent {
  color: var(--accent-red);
}

.subject-stats-mini .stat-cancelled {
  color: #64748b;
}

/* Week Boxes Grid */
.week-boxes-grid {
  display: grid;
  grid-template-columns: repeat(14, 1fr);
  gap: 6px;
}

.week-box {
  position: relative;
  aspect-ratio: 1;
  border-radius: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 800;
  cursor: default;
  transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1);
  border: 1px solid transparent;
  min-width: 0;
}

.week-box .week-num {
  font-size: 15px;
  font-weight: 900;
  line-height: 1;
  margin-bottom: 2px;
}

.week-box .week-label {
  font-size: 9px;
  font-weight: 600;
  opacity: 0.8;
  text-transform: uppercase;
  letter-spacing: 0.3px;
}

/* Week Box States */
.week-box.present {
  background: rgba(52, 211, 153, 0.15);
  border-color: rgba(52, 211, 153, 0.3);
  color: var(--accent-green);
}

.week-box.present:hover {
  background: rgba(52, 211, 153, 0.25);
  border-color: rgba(52, 211, 153, 0.5);
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 4px 16px rgba(52, 211, 153, 0.3);
}

.week-box.absent {
  background: rgba(248, 113, 113, 0.15);
  border-color: rgba(248, 113, 113, 0.3);
  color: var(--accent-red);
}

.week-box.absent:hover {
  background: rgba(248, 113, 113, 0.25);
  border-color: rgba(248, 113, 113, 0.5);
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 4px 16px rgba(248, 113, 113, 0.3);
}

.week-box.cancelled {
  background: rgba(100, 116, 139, 0.15);
  border-color: rgba(100, 116, 139, 0.25);
  color: #94a3b8;
}

.week-box.cancelled:hover {
  background: rgba(100, 116, 139, 0.25);
  border-color: rgba(100, 116, 139, 0.4);
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 4px 16px rgba(100, 116, 139, 0.2);
}

.week-box.empty {
  background: rgba(255, 255, 255, 0.03);
  border-color: rgba(255, 255, 255, 0.08);
  color: var(--text-muted);
}

.week-box.empty:hover {
  background: rgba(255, 255, 255, 0.06);
  border-color: rgba(255, 255, 255, 0.15);
  transform: translateY(-1px);
}

/* Status icon inside box */
.week-box .status-icon {
  position: absolute;
  top: 4px;
  right: 4px;
  font-size: 8px;
  opacity: 0.7;
}

/* Tooltip */
.week-box[title] {
  cursor: help;
}

/* Entrance animation for week boxes */
.week-box {
  animation: weekBoxIn 0.4s cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes weekBoxIn {
  from {
    opacity: 0;
    transform: scale(0.7);
  }

  to {
    opacity: 1;
    transform: scale(1);
  }
}

/* Progress bar under subject name */
.week-progress-bar {
  width: 100%;
  height: 4px;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 4px;
  margin-bottom: 14px;
  overflow: hidden;
}

.week-progress-fill {
  height: 100%;
  border-radius: 4px;
  transition: width 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}

.week-progress-fill.fill-green {
  background: linear-gradient(90deg, var(--accent-green), #6ee7b7);
  box-shadow: 0 0 8px rgba(52, 211, 153, 0.4);
}

.week-progress-fill.fill-orange {
  background: linear-gradient(90deg, var(--accent-orange), #fbbf24);
  box-shadow: 0 0 8px rgba(251, 146, 60, 0.4);
}

.week-progress-fill.fill-red {
  background: linear-gradient(90deg, var(--accent-red), #fca5a5);
  box-shadow: 0 0 8px rgba(248, 113, 113, 0.4);
}

/* Empty state for tracker */
.tracker-empty-state {
  text-align: center;
  padding: 40px 20px;
  color: var(--text-muted);
}

.tracker-empty-state i {
  font-size: 36px;
  margin-bottom: 12px;
  display: block;
  opacity: 0.3;
}

.tracker-empty-state p {
  font-size: 13px;
  font-weight: 600;
}

/* ── Responsive: Week Tracker ── */
@media (max-width: 900px) {
  .week-boxes-grid {
    grid-template-columns: repeat(7, 1fr);
    gap: 5px;
  }

  .weekly-tracker-header {
    flex-direction: column;
    align-items: flex-start;
  }
}

@media (max-width: 500px) {
  .week-boxes-grid {
    grid-template-columns: repeat(7, 1fr);
    gap: 4px;
  }

  .week-box .week-label {
    display: none;
  }

  .week-box .week-num {
    font-size: 12px;
  }

  .week-subject-card {
    padding: 14px;
  }
}

/* ==========================================
   Subject Weeks Modal
   ========================================== */
.tracker-weeks-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8px;
}

.week-box {
  border-radius: 10px;
  padding: 12px 6px;
  text-align: center;
  cursor: default;
  transition: transform 0.2s;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.week-box:hover {
  transform: scale(1.05);
}

.week-num {
  font-size: 18px;
  font-weight: 800;
  line-height: 1;
}

.week-label {
  font-size: 10px;
  font-weight: 600;
  opacity: 0.85;
}

.week-present {
  background: rgba(52, 211, 153, 0.2);
  border: 2px solid var(--accent-green);
  color: var(--accent-green);
}

.week-absent {
  background: rgba(239, 68, 68, 0.2);
  border: 2px solid var(--accent-red);
  color: var(--accent-red);
}

.week-cancelled {
  background: rgba(251, 146, 60, 0.2);
  border: 2px solid var(--accent-orange);
  color: var(--accent-orange);
}

.week-admin {
  background: rgba(0, 212, 255, 0.2);
  border: 2px solid var(--accent-cyan);
  color: var(--accent-cyan);
}

.week-empty {
  background: var(--bg-secondary);
  border: 2px solid var(--border-color);
  color: var(--text-muted);
}

/* =========================================================
   ATTENDANCE BADGE (pill shape on subject cards)
   ========================================================= */
.attendance-badge {
  display: inline-block;
  padding: 3px 12px;
  border-radius: 50px;
  font-size: 12px;
  font-weight: 700;
  line-height: 1.4;
  white-space: nowrap;
}

.badge-green {
  background: rgba(34, 197, 94, 0.18);
  color: #22c55e;
  border: 1px solid rgba(34, 197, 94, 0.35);
}

.badge-yellow {
  background: rgba(234, 179, 8, 0.18);
  color: #eab308;
  border: 1px solid rgba(234, 179, 8, 0.35);
}

.badge-red {
  background: rgba(239, 68, 68, 0.18);
  color: #ef4444;
  border: 1px solid rgba(239, 68, 68, 0.35);
}

/* ── Subject card header: flex between name and badge ── */
.subject-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 10px;
}

/* =========================================================
   ATTENDANCE CHARTS (Student Dashboard)
   ========================================================= */
.charts-wrapper {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  margin-top: 2rem;
  align-items: start;
}

.chart-box {
  background: var(--bg-primary);
  border-radius: 12px;
  padding: 1.25rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  width: 100%;
  min-height: 300px;
  display: flex;
  flex-direction: column;
}

.chart-box canvas {
  flex: 1;
  max-height: 250px;
}

.chart-title {
  text-align: center;
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 16px;
  letter-spacing: 0.2px;
}

/* Responsive: single column on small screens */
@media (max-width: 640px) {
  .charts-wrapper {
    grid-template-columns: 1fr;
  }
}

/* =========================================================
   WARNINGS SYSTEM
   ========================================================= */
.warning-banner {
  display: flex;
  align-items: center;
  gap: 12px;
  background: rgba(255, 152, 0, 0.12);
  border: 1px solid var(--accent-orange);
  border-radius: 10px;
  padding: 14px 18px;
  margin-bottom: 12px;
  color: var(--text-primary);
}

.warning-banner i {
  color: var(--accent-orange);
  font-size: 22px;
  flex-shrink: 0;
}

.warning-banner strong {
  display: block;
  font-size: 14px;
  margin-bottom: 4px;
}

.warning-banner span {
  font-size: 12px;
  color: var(--text-muted);
}

.warnings-section {
  background: var(--bg-secondary);
  border-radius: 12px;
  padding: 16px;
  margin: 16px 0;
  border: 1px solid rgba(255, 152, 0, 0.3);
}

.warnings-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 15px;
  font-weight: 700;
  color: var(--accent-orange);
  margin-bottom: 12px;
}

.warning-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
  flex-wrap: wrap;
}

.warning-item:last-child {
  border-bottom: none;
}

.warning-name {
  font-weight: 700;
  font-size: 13px;
  flex: 1;
}

.warning-subject {
  font-size: 12px;
  color: var(--accent-cyan);
}

.warning-count {
  font-size: 12px;
  color: var(--accent-red);
  font-weight: 700;
}

.btn-warn-notify {
  background: rgba(255, 152, 0, 0.15);
  border: 1px solid var(--accent-orange);
  color: var(--accent-orange);
  border-radius: 6px;
  padding: 4px 12px;
  font-size: 12px;
  cursor: pointer;
  font-family: 'Cairo', sans-serif;
}

.btn-warn-notify:hover {
  background: rgba(255, 152, 0, 0.3);
}

/* Skeleton pulse for loading states */
@keyframes pulse {

  0%,
  100% {
    opacity: 1;
  }

  50% {
    opacity: 0.4;
  }
}

/* =========================================================
   LIGHT THEME — FULL OVERRIDES
   ========================================================= */
body.light-theme {
  --bg-primary: #f0f4f8;
  --bg-secondary: #e8edf2;
  --bg-card: #ffffff;
  --bg-sidebar: #1a2035;
  --text-primary: #1a2035;
  --text-secondary: #4a5568;
  --text-muted: #718096;
  --border: #e2e8f0;
  --border-light: #edf2f7;
}

body.light-theme::before {
  background: linear-gradient(160deg, #f0f4f8 0%, #e8edf2 100%);
}

body.light-theme .sidebar {
  background: #1a2035;
  border-color: #1a2035;
}

body.light-theme .sidebar .nav-item {
  color: rgba(255, 255, 255, 0.7);
}

body.light-theme .sidebar .nav-item:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #fff;
}

body.light-theme .sidebar .nav-item.active {
  color: var(--accent-cyan);
}

body.light-theme .sidebar .nav-label {
  color: rgba(255, 255, 255, 0.35);
}

body.light-theme .sidebar .user-info .name {
  color: #fff;
}

body.light-theme .topbar {
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
  box-shadow: 0 1px 8px rgba(0, 0, 0, 0.06);
}

body.light-theme .page-title {
  color: #1a2035;
}

body.light-theme .stat-card {
  background: #ffffff;
  border-color: #e2e8f0;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

body.light-theme .stat-card .label {
  color: #4a5568;
}

body.light-theme .card {
  background: #ffffff;
  border-color: #e2e8f0;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

body.light-theme .card-title {
  color: #1a2035;
}

body.light-theme tbody td {
  color: #4a5568;
}

body.light-theme tbody tr:hover td {
  background: #f7fafc;
  color: #1a2035;
}

body.light-theme thead th {
  color: #718096;
  background: #f7fafc;
}

body.light-theme .absence-item {
  background: #f7fafc;
  border-color: #e2e8f0;
}

body.light-theme .absence-name {
  color: #1a2035;
}

body.light-theme .session-control-bar {
  background: #ffffff;
  border-color: #e2e8f0;
}

body.light-theme .filter-input,
body.light-theme .filter-select {
  background: #ffffff;
  border-color: #e2e8f0;
  color: #1a2035;
}

body.light-theme .student-settings-dropdown {
  background: #ffffff;
  border-color: #e2e8f0;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
}

body.light-theme .ssd-item {
  color: #4a5568;
}

body.light-theme .ssd-item:hover {
  background: #f7fafc;
  color: #1a2035;
}
```

## frontend/templates/index.html
- **Description:** Source code and definitions for `frontend/templates/index.html`.

```html
<!DOCTYPE html>
<html lang="ar" dir="rtl">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>مشرف - نظام الحضور الذكي</title>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700;900&display=swap"
    rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css" />
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
  <link rel="stylesheet" href="/static/style.css">
</head>

<body>

  <!-- ===================== LOGIN ===================== -->
  <div id="login-page" style="display:none;">
    <div class="login-bg">
      <div class="orb orb-1"></div>
      <div class="orb orb-2"></div>
    </div>
    <div class="login-grid"></div>
    <!-- Language Toggle -->
    <div class="lang-toggle" id="login-lang-toggle">
      <button class="lang-btn active" onclick="setLanguage('ar')" id="lang-ar">
        <span>🇪🇬</span> عربي
      </button>
      <button class="lang-btn" onclick="setLanguage('en')" id="lang-en">
        <span>🇺🇸</span> English
      </button>
    </div>

    <div class="login-box">
      <div class="login-logo">
        <img src="/static/uploads/logo.png" alt="Mushref Logo"
          style="width: 180px; height: 180px; object-fit: contain; margin-bottom: 12px;">
        <h1 data-ar="مشرف" data-en="MUSHREF">مشرف</h1>
        <p data-ar="نظام الحضور الذكي بتقنية NFC" data-en="Smart Attendance System with NFC">نظام الحضور الذكي بتقنية
          NFC</p>
      </div>

      <div class="login-role-tabs">
        <button class="role-tab active" onclick="setRole('doctor')" data-ar="الدكتور" data-en="Doctor">
          <i class="fas fa-chalkboard-teacher"></i> <span>الدكتور</span>
        </button>
        <button class="role-tab" onclick="setRole('student')" data-ar="الطالب" data-en="Student">
          <i class="fas fa-user-graduate"></i> <span>الطالب</span>
        </button>
      </div>

      <div class="form-group">
        <label data-ar="اسم المستخدم" data-en="Username">اسم المستخدم</label>
        <div class="input-wrap">
          <input type="text" data-placeholder-ar="أدخل اسم المستخدم" data-placeholder-en="Enter your username"
            id="username-input">
          <i class="fas fa-user"></i>
        </div>
      </div>

      <div class="form-group">
        <label data-ar="كلمة المرور" data-en="Password">كلمة المرور</label>
        <div class="input-wrap">
          <input type="password" data-placeholder-ar="أدخل كلمة المرور" data-placeholder-en="Enter your password"
            id="password-input">
          <i class="fas fa-lock"></i>
        </div>
      </div>

      <div class="form-extras">
        <label class="remember-me">
          <input type="checkbox">
          <span data-ar="تذكرني" data-en="Remember me">تذكرني</span>
        </label>
        <a href="#" class="forgot-link" data-ar="نسيت كلمة المرور؟" data-en="Forgot Password?"
          onclick="event.preventDefault(); openForgotPassword();">نسيت كلمة المرور؟</a>
      </div>

      <button class="btn-login" onclick="doLogin()">
        <i class="fas fa-arrow-right-to-bracket"></i>
        <span data-ar="تسجيل الدخول" data-en="Login">تسجيل الدخول</span>
      </button>
    </div>
  </div>

  <!-- ===================== DOCTOR DASHBOARD ===================== -->
  <div id="dashboard-page" style="display:none;">
    <div class="layout">
      <aside class="sidebar">
        <!-- ✅ Logo with actual image -->
        <div class="sidebar-logo">
          <img src="/static/uploads/logo.png" alt="Logo"
            style="width:36px;height:36px;border-radius:10px;object-fit:contain;">
          <span data-ar="مشرف" data-en="Mushref">مشرف</span>
        </div>

        <div class="nav-section">
          <div class="nav-label" data-ar="الرئيسية" data-en="Main">الرئيسية</div>
          <div class="nav-item active" onclick="showPage('overview', this)" data-ar="لوحة التحكم" data-en="Dashboard">
            <i class="fas fa-grid-2"></i> <span>لوحة التحكم</span>
          </div>
        </div>

        <div class="nav-section">
          <div class="nav-label" data-ar="الإدارة" data-en="Management">الإدارة</div>

          <div class="nav-item" onclick="showPage('drive', this)" data-ar="مركز المواد الأكاديمية"
            data-en="Academic Drive">
            <i class="fas fa-folder-open"></i> <span>مركز المواد الأكاديمية</span>
            <span id="drive-notif-badge"
              style="display:none;background:var(--accent-red);color:#fff;border-radius:10px;padding:2px 6px;font-size:10px;margin-right:auto;">0</span>
          </div>

          <div class="nav-item" onclick="showPage('grades', this)" data-ar="الدرجات" data-en="Grades">
            <i class="fas fa-graduation-cap"></i> <span>الدرجات</span>
          </div>

          <div class="nav-item" onclick="showPage('notifications', this)" data-ar="إشعارات الغياب"
            data-en="Absence Notifications">
            <i class="fas fa-envelope"></i> <span>إشعارات الغياب</span>
          </div>
        </div>

        <div class="nav-section">
          <div class="nav-label" data-ar="التحليلات" data-en="Analytics">التحليلات</div>
          <div class="nav-item" onclick="showPage('reports', this)" data-ar="التقارير" data-en="Reports">
            <i class="fas fa-chart-line"></i> <span>التقارير</span>
          </div>
        </div>

        <!-- ✅ Clickable Doctor Profile -->
        <div class="sidebar-bottom">
          <div class="user-card" onclick="openDoctorProfile()" style="cursor:pointer;" title="اضغط لعرض الملف الشخصي">
            <div class="user-avatar" id="doctor-avatar">دم</div>
            <div class="user-info">
              <div class="name" id="doctor-name">د. محمد أحمد</div>
              <div class="role" id="doctor-role">مشرف النظام</div>
            </div>
            <i class="fas fa-chevron-left" style="color:var(--text-muted);font-size:11px;margin-right:auto;"></i>
          </div>
        </div>
      </aside>

      <main class="main-content">
        <!-- ✅ Topbar with language switcher -->
        <div class="topbar">
          <div style="display:flex;flex-direction:column;justify-content:center;">
            <div style="display:flex;align-items:center;gap:14px;">
              <span class="page-title" id="page-title" data-ar="لوحة التحكم" data-en="Dashboard">لوحة التحكم</span>

              <div class="live-badge" id="nfc-status-badge">
                <div class="live-dot"></div> <span data-ar="مباشر الآن" data-en="Live Now">مباشر الآن</span>
              </div>
            </div>
          </div>
          <div class="topbar-actions" id="topbar-actions" style="display:flex; align-items:center; gap:12px;">
            <!-- ⚙️ Settings gear with dropdown -->
            <div class="topbar-settings-wrap" style="position:relative;">
              <button class="theme-toggle-btn" onclick="toggleDoctorSettingsDropdown(event)" id="doctor-settings-gear"
                title="الإعدادات">
                <i class="fas fa-cog"></i>
              </button>
              <div class="student-settings-dropdown" id="doctor-settings-dropdown">
                <div class="ssd-item"
                  onclick="toggleTheme(); document.getElementById('doctor-settings-dropdown').classList.remove('open');">
                  <i class="fas fa-moon" id="doc-theme-icon"></i>
                  <span id="ssd-theme-text">الوضع النهاري</span>
                </div>
                <div class="ssd-item" onclick="toggleDoctorLang()">
                  <i class="fas fa-globe"></i>
                  <span id="doc-lang-text" data-ar="English" data-en="العربية">English</span>
                </div>
                <div class="ssd-divider"></div>
                <div class="ssd-item ssd-logout" onclick="doLogout()">
                  <i class="fas fa-right-from-bracket"></i>
                  <span data-ar="تسجيل خروج" data-en="Logout">تسجيل خروج</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- =============== PAGE: OVERVIEW (merged with live) =============== -->
        <div class="page active" id="page-overview">

          <!-- ✅ NFC Session Control Bar -->
          <div class="session-control-bar" id="session-control-bar">
            <div class="session-info">
              <div class="session-status" id="session-status">
                <i class="fas fa-circle" style="color:var(--accent-red);font-size:8px;"></i>
                <span data-ar="لا توجد جلسة نشطة" data-en="No Active Session" id="session-status-text">لا توجد جلسة
                  نشطة</span>
              </div>
              <div id="session-timer" style="font-size:22px;font-weight:900;color:var(--accent-cyan);display:none;">
                00:00:00</div>
            </div>
            <div class="session-actions">
              <select id="session-subject-select" class="filter-select"
                style="min-width:180px;padding:8px 12px;font-size:13px;font-weight:700;"
                onchange="onSubjectChange(this.value)">
                <option value="">اختر المادة</option>
              </select>
              <button class="btn-action btn-primary" id="btn-start-session" onclick="startSession()">
                <i class="fas fa-play"></i> <span data-ar="بدء الجلسة" data-en="Start Session">بدء الجلسة</span>
              </button>
              <button class="btn-action btn-secondary" id="btn-stop-session" onclick="stopSession()"
                style="display:none;">
                <i class="fas fa-stop"></i> <span data-ar="إنهاء الجلسة" data-en="End Session">إنهاء الجلسة</span>
              </button>

              <button class="btn-action btn-secondary" onclick="exportCurrentSession()">
                <i class="fas fa-file-arrow-down"></i> <span data-ar="تصدير Excel" data-en="Export Excel">تصدير
                  Excel</span>
              </button>
            </div>
          </div>

          <!-- ✅ Last scanned student -->
          <div id="last-scanned" class="last-scanned-card" style="display:none;">
            <div class="scan-success-icon"><i class="fas fa-check-circle"></i></div>
            <img id="last-scanned-photo" src="/static/default_avatar.png"
              style="width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid var(--accent-green);">
            <div>
              <div id="last-scanned-name" style="font-weight:800;font-size:15px;"></div>
              <div id="last-scanned-time" style="font-size:12px;color:var(--text-secondary);"></div>
            </div>
          </div>

          <!-- Stats Cards -->
          <div class="stats-grid">
            <div class="stat-card stat-purple">
              <div class="corner-icon"><i class="fas fa-users"></i></div>
              <div class="value" id="doctor-stat-total">—</div>
              <div class="label" data-ar="إجمالي الطلاب" data-en="Total Students">إجمالي الطلاب</div>
            </div>
            <!-- ✅ Box 2: Live Attendance (الحضور الآن) -->
            <div class="stat-card stat-green" id="doctor-stat-live-card">
              <div class="corner-icon"><i class="fas fa-signal"></i></div>
              <div class="value" id="doctor-stat-live" style="color:var(--accent-green);">0</div>
              <div class="label" data-ar="الحضور الآن" data-en="Live Attendance">الحضور الآن</div>
            </div>
            <!-- ✅ Box 3: At Risk (طلاب في خطر) - Clickable -->
            <div class="stat-card stat-red" style="cursor: pointer; transition: transform 0.2s;"
              onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'"
              onclick="openAtRiskModal()">
              <div class="corner-icon"><i class="fas fa-triangle-exclamation"></i></div>
              <div class="value" id="doctor-stat-risk" style="color:var(--accent-red);">—</div>
              <div class="label" data-ar="طلاب في خطر" data-en="At-Risk Students">طلاب في خطر</div>
            </div>
            <!-- ✅ Box 4: Admin Attendance (حضور إداري) - Clickable -->
            <div class="stat-card stat-cyan" style="cursor: pointer; transition: transform 0.2s;"
              onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'"
              onclick="openAdminAttendanceModal()">
              <div class="corner-icon"><i class="fas fa-stamp"></i></div>
              <div class="value" id="doctor-stat-admin" style="color:var(--accent-cyan);"><i class="fas fa-plus"></i>
              </div>
              <div class="label" data-ar="حضور إداري" data-en="Admin Attendance">حضور إداري</div>
            </div>
          </div>



          <!-- ✅ Merged: Live Attendance Table + Absent Students (NOW ON TOP) -->
          <div class="bottom-grid">
            <div class="card">
              <div class="card-header">
                <span class="card-title" data-ar="الحضور المباشر" data-en="Live Attendance">الحضور المباشر</span>
                <div style="display:flex;align-items:center;gap:8px;">
                  <span id="live-count-badge"
                    style="font-size:12px;background:rgba(0,230,118,0.15);color:var(--accent-green);padding:4px 10px;border-radius:20px;font-weight:700;">0</span>
                  <!-- Update File button (hidden by default) -->
                  <button id="update-file-badge" onclick="clickUpdateFileBadge()" title="تحديث الملف" style="display:none;background:rgba(255,179,0,0.12);border:1px solid rgba(255,179,0,0.3);
                           color:#ffb300;border-radius:8px;padding:4px 10px;
                           font-size:12px;font-weight:700;cursor:pointer;font-family:Cairo,sans-serif;
                           align-items:center;gap:5px;">
                    <i class="fas fa-file-arrow-up"></i>
                    <span data-ar="تحديث الملف" data-en="Update File">تحديث الملف</span>
                  </button>
                </div>
              </div>
              <div class="card-body" style="padding:0;">
                <div class="table-wrap">
                  <table>
                    <thead>
                      <tr>
                        <th data-ar="الطالب" data-en="Student">الطالب</th>
                        <th data-ar="المادة" data-en="Subject">المادة</th>
                        <th data-ar="الوقت" data-en="Time">الوقت</th>
                        <th data-ar="الحالة" data-en="Status">الحالة</th>
                      </tr>
                    </thead>
                    <tbody id="live-tbody">
                      <tr>
                        <td colspan="4" style="text-align:center;padding:20px;color:var(--text-muted);"><i
                            class="fas fa-spinner fa-spin"></i> <span data-ar="جاري التحميل..."
                            data-en="Loading...">جاري التحميل...</span></td>
                      </tr>
                    </tbody>
                  </table>
                </div>

                <!-- Gate Violations Panel -->
                <div id="gate-violations-panel"
                  style="display:none; margin: 15px; border: 1px solid var(--accent-orange); border-radius: var(--radius-sm); background: rgba(251, 146, 60, 0.05);">
                  <div
                    style="padding: 12px 16px; border-bottom: 1px solid rgba(251, 146, 60, 0.2); font-weight: bold; color: var(--accent-orange); display: flex; align-items: center; gap: 8px;">
                    <i class="fas fa-exclamation-triangle"></i> محاولات تسجيل بدون بوابة
                  </div>
                  <div id="gate-violations-list"
                    style="padding: 8px 16px; display: flex; flex-direction: column; gap: 8px;">
                    <!-- Items will be injected here -->
                  </div>
                </div>

              </div>
            </div>
            <div class="card">
              <div class="card-header">
                <span class="card-title" data-ar="الطلاب الغائبون" data-en="Absent Students">الطلاب الغائبون</span>
              </div>
              <div class="card-body">
                <div class="absence-list">
                  <div style="text-align:center;color:var(--text-muted);padding:20px;"><i
                      class="fas fa-spinner fa-spin"></i></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Charts (NOW ON BOTTOM) -->
          <div class="charts-grid">
            <div class="card">
              <div class="card-header">
                <span class="card-title" data-ar="نسبة الحضور اليوم" data-en="Today's Attendance">نسبة الحضور
                  اليوم</span>
              </div>
              <div class="card-body" style="display:flex;flex-direction:column;align-items:center;">
                <canvas id="donutChart" width="180" height="180"></canvas>
                <div style="display:flex;gap:20px;margin-top:16px;">
                  <div style="display:flex;align-items:center;gap:6px;font-size:12px;">
                    <span
                      style="width:10px;height:10px;border-radius:50%;background:var(--accent-green);display:block;"></span>
                    <span style="color:var(--text-secondary);" data-ar="حاضر" data-en="Present">حاضر: <b
                        id="donut-present-pct" style="color:var(--accent-green);">—</b></span>
                  </div>
                  <div style="display:flex;align-items:center;gap:6px;font-size:12px;">
                    <span
                      style="width:10px;height:10px;border-radius:50%;background:var(--accent-red);display:block;"></span>
                    <span style="color:var(--text-secondary);" data-ar="غائب" data-en="Absent">غائب: <b
                        id="donut-absent-pct" style="color:var(--accent-red);">—</b></span>
                  </div>
                </div>
              </div>
            </div>
            <div class="card">
              <div class="card-header">
                <span class="card-title" data-ar="الحضور الأسبوعي" data-en="Weekly Attendance">الحضور الأسبوعي</span>
              </div>
              <div class="card-body">
                <canvas id="lineChart" height="160"></canvas>
              </div>
            </div>
          </div>


        </div>
        <!-- END PAGE: OVERVIEW -->

        <!-- =============== PAGE: GRADES =============== -->
        <div class="page" id="page-grades">

          <div class="card" style="margin-bottom:20px;">
            <div class="card-header">
              <span class="card-title" data-ar="إعدادات التقييم" data-en="Evaluation Settings"><i
                  class="fas fa-cog"></i> إعدادات التقييم</span>
              <select class="filter-select" id="grades-subject-filter" onchange="loadGrades(this.value)">
                <option value="">اختر المادة</option>
              </select>
            </div>
            <div class="card-body">
              <div style="display:flex;gap:10px;align-items:flex-end;">
                <div style="flex:1;">
                  <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                    data-ar="اسم التقييم (مثال: ميدتيرم، مشروع)" data-en="Evaluation Name">اسم التقييم (مثال: ميدتيرم،
                    مشروع)</label>
                  <input type="text" id="new-comp-name" class="filter-select" style="width:100%;"
                    placeholder="اسم التقييم">
                </div>
                <div style="flex:1;">
                  <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                    data-ar="الدرجة العظمى" data-en="Max Score">الدرجة العظمى</label>
                  <input type="number" id="new-comp-max" class="filter-select" style="width:100%;"
                    placeholder="الدرجة العظمى">
                </div>
                <div>
                  <button class="btn-action btn-secondary" onclick="addGradeComponent()">
                    <i class="fas fa-plus"></i> <span data-ar="إضافة" data-en="Add">إضافة</span>
                  </button>
                </div>
              </div>
              <div id="components-list" style="margin-top:15px;display:flex;flex-wrap:wrap;gap:10px;">
                <!-- dynamic badges -->
              </div>
            </div>
          </div>

          <div class="card">
            <div class="card-header">
              <span class="card-title" data-ar="رصد الدرجات" data-en="Enter Grades"><i
                  class="fas fa-graduation-cap"></i> رصد الدرجات</span>
              <button class="btn-action btn-primary" onclick="saveAllGrades()" style="white-space:nowrap;">
                <i class="fas fa-save"></i> <span data-ar="حفظ الكل وإشعار الطلاب" data-en="Save & Notify">حفظ الكل
                  وإشعار الطلاب</span>
              </button>
            </div>
            <div class="card-body" style="padding:0;">
              <div class="table-wrap">
                <table>
                  <thead id="grades-thead">
                    <tr>
                      <th data-ar="الطالب" data-en="Student">الطالب</th>
                      <th data-ar="المجموع" data-en="Total">المجموع</th>
                    </tr>
                  </thead>
                  <tbody id="grades-tbody">
                    <tr>
                      <td colspan="2" style="text-align:center;padding:30px;color:var(--text-muted);">
                        <i class="fas fa-graduation-cap"
                          style="font-size:32px;margin-bottom:10px;display:block;opacity:0.3;"></i>
                        اختر مادة لعرض الدرجات
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>

        <!-- =============== PAGE: ACADEMIC DRIVE =============== -->
        <div class="page" id="page-drive">
          <div class="card" style="margin-bottom:20px;">
            <div class="card-header">
              <span class="card-title" data-ar="المادة" data-en="Subject"><i class="fas fa-book"></i> المادة</span>
              <select class="filter-select" id="drive-subject-filter" onchange="loadDriveData(this.value)">
                <option value="">اختر المادة</option>
              </select>
            </div>
          </div>

          <div id="drive-content-wrapper"
            style="display:none; grid-template-columns:repeat(auto-fit, minmax(400px, 1fr)); gap:20px;">
            <!-- Section 1: Materials -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-file-pdf"></i> المواد التعليمية</span>
              </div>
              <div class="card-body">
                <form id="form-upload-material" onsubmit="uploadDriveMaterial(event)">
                  <input type="text" id="mat-title" placeholder="عنوان الملف" required class="filter-select"
                    style="width:100%;margin-bottom:10px;">
                  <textarea id="mat-desc" placeholder="وصف الملف (اختياري)" class="filter-select"
                    style="width:100%;margin-bottom:10px;resize:vertical;"></textarea>
                  <input type="file" id="mat-file" required
                    style="margin-bottom:10px;width:100%;background:rgba(255,255,255,0.05);padding:10px;border-radius:8px;">
                  <button type="submit" class="btn-action btn-primary" style="width:100%;justify-content:center;"><i
                      class="fas fa-upload"></i> رفع ملف</button>
                </form>
                <hr style="border-color:var(--border);margin:15px 0;">
                <div id="drive-materials-list"
                  style="max-height:200px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 2: Videos -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-video"></i> الفيديوهات</span>
              </div>
              <div class="card-body">
                <form id="form-upload-video" onsubmit="uploadDriveVideo(event)">
                  <input type="text" id="vid-title" placeholder="عنوان الفيديو" required class="filter-select"
                    style="width:100%;margin-bottom:10px;">
                  <select id="vid-type" class="filter-select" style="width:100%;margin-bottom:10px;"
                    onchange="document.getElementById('vid-file-wrap').style.display=this.value==='upload'?'block':'none';document.getElementById('vid-url-wrap').style.display=this.value==='youtube'?'block':'none';">
                    <option value="youtube">رابط YouTube</option>
                    <option value="upload">رفع فيديو مباشر</option>
                  </select>
                  <div id="vid-url-wrap"><input type="url" id="vid-url" placeholder="رابط يوتيوب" class="filter-select"
                      style="width:100%;margin-bottom:10px;"></div>
                  <div id="vid-file-wrap" style="display:none;"><input type="file" accept="video/*" id="vid-file"
                      style="margin-bottom:10px;width:100%;background:rgba(255,255,255,0.05);padding:10px;border-radius:8px;">
                  </div>
                  <button type="submit" class="btn-action btn-primary" style="width:100%;justify-content:center;"><i
                      class="fas fa-plus"></i> إضافة فيديو</button>
                </form>
                <hr style="border-color:var(--border);margin:15px 0;">
                <div id="drive-videos-list"
                  style="max-height:200px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 3: Exams -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-file-signature"></i> الامتحانات والمراجعات</span>
              </div>
              <div class="card-body">
                <form id="form-upload-exam" onsubmit="uploadDriveExam(event)">
                  <input type="text" id="ex-title" placeholder="عنوان الامتحان/الواجب" required class="filter-select"
                    style="width:100%;margin-bottom:10px;">
                  <select id="ex-category" class="filter-select" style="width:100%;margin-bottom:10px;">
                    <option value="امتحان">امتحان</option>
                    <option value="مراجعة">مراجعة</option>
                    <option value="شيت">شيت</option>
                    <option value="واجب">واجب</option>
                  </select>
                  <input type="date" id="ex-date" class="filter-select" style="width:100%;margin-bottom:10px;"
                    title="تاريخ التسليم">
                  <input type="file" id="ex-file"
                    style="margin-bottom:10px;width:100%;background:rgba(255,255,255,0.05);padding:10px;border-radius:8px;">
                  <button type="submit" class="btn-action btn-primary" style="width:100%;justify-content:center;"><i
                      class="fas fa-upload"></i> إضافة امتحان/واجب</button>
                </form>
                <hr style="border-color:var(--border);margin:15px 0;">
                <div id="drive-exams-list"
                  style="max-height:200px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 4: Announcements -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-bullhorn"></i> الإعلانات</span>
              </div>
              <div class="card-body">
                <form id="form-upload-announcement" onsubmit="uploadDriveAnnouncement(event)">
                  <input type="text" id="ann-title" placeholder="عنوان الإعلان" required class="filter-select"
                    style="width:100%;margin-bottom:10px;">
                  <select id="ann-priority" class="filter-select" style="width:100%;margin-bottom:10px;">
                    <option value="عادي">عادي</option>
                    <option value="مهم">مهم</option>
                    <option value="عاجل">عاجل</option>
                  </select>
                  <textarea id="ann-body" placeholder="نص الإعلان..." required class="filter-select"
                    style="width:100%;height:80px;margin-bottom:10px;resize:vertical;"></textarea>
                  <button type="submit" class="btn-action btn-primary" style="width:100%;justify-content:center;"><i
                      class="fas fa-paper-plane"></i> نشر إعلان</button>
                </form>
                <hr style="border-color:var(--border);margin:15px 0;">
                <div id="drive-announcements-list"
                  style="max-height:200px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- =============== PAGE: NOTIFICATIONS =============== -->
        <div class="page" id="page-notifications">
          <div class="notif-layout">
            <div>
              <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">
                <h3 style="font-size:15px;font-weight:800;" data-ar="الطلاب الغائبون" data-en="Absent Students">الطلاب
                  الغائبون</h3>
                <span style="color:var(--accent-cyan);font-size:13px;cursor:pointer;font-weight:700;"
                  onclick="selectAll()" data-ar="تحديد الكل" data-en="Select All">تحديد الكل</span>
              </div>
              <div class="absent-students-list">
                <div style="text-align:center;padding:20px;color:var(--text-muted);"><i
                    class="fas fa-spinner fa-spin"></i>
                </div>
              </div>
            </div>
            <div class="msg-preview">
              <h3 data-ar="معاينة الرسالة" data-en="Message Preview">معاينة الرسالة</h3>
              <div style="display:flex;gap:10px;margin-bottom:10px;">
                <select id="notify-type" class="filter-select" style="flex:1;" onchange="updateNotifyMessage()">
                  <option value="محاضرة">محاضرة</option>
                  <option value="سكشن">سكشن</option>
                </select>
                <select id="notify-subject" class="filter-select" style="flex:2;" onchange="updateNotifyMessage()">
                  <option value="">(اختر المادة)</option>
                </select>
              </div>
              <input class="msg-subject" type="text" value="إشعار غياب - جامعة الزقازيق الأهلية">
              <textarea class="msg-body">عزيزي الطالب/ة،

نود إعلامك بأنه تم رصد تأخرك أو غيابك عن بعض المحاضرات مؤخراً.
يرجى مراجعة سجل غيابك على النظام.

يرجى مراعاة الحضور المنتظم لتجنب الحرمان من دخول الامتحان.

في حالة وجود عذر رسمي، يرجى تقديمه لشؤون الطلاب.

مع تحيات،
إدارة الكلية</textarea>
              <div style="margin-top:14px;">
                <button class="btn-action btn-primary" style="width:100%;justify-content:center;"
                  onclick="sendSelectedNotifications()">
                  <i class="fas fa-paper-plane"></i> <span data-ar="إرسال إلى المحددين" data-en="Send to Selected">إرسال
                    إلى المحددين</span>
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- =============== PAGE: REPORTS =============== -->
        <div class="page" id="page-reports">
          <div class="report-settings">
            <h3 data-ar="إعدادات التقرير" data-en="Report Settings">إعدادات التقرير</h3>
            <div class="settings-grid">
              <div>
                <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                  data-ar="من تاريخ" data-en="From Date">من تاريخ</label>
                <input class="filter-select" id="report-from" type="date" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                  data-ar="إلى تاريخ" data-en="To Date">إلى تاريخ</label>
                <input class="filter-select" id="report-to" type="date" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                  data-ar="المادة" data-en="Subject">المادة</label>
                <select class="filter-select" id="report-subject-filter" style="width:100%;">
                  <option value="">جميع المواد</option>
                </select>
              </div>
              <div>
                <label style="font-size:12px;color:var(--text-secondary);display:block;margin-bottom:6px;"
                  data-ar="القسم" data-en="Department">القسم</label>
                <select class="filter-select" id="report-department-filter" style="width:100%;">
                  <option value="AI">ذكاء اصطناعي (AI)</option>
                  <option value="Medical">معلوماتية طبية</option>
                  <option value="Aviation">نظم طيران</option>
                </select>
              </div>
            </div>
          </div>
          <div class="card report-preview">
            <div class="card-header">
              <span class="card-title" data-ar="معاينة التقرير" data-en="Report Preview">معاينة التقرير</span>
              <div style="display:flex;gap:8px;">
                <button class="btn-action btn-secondary" onclick="exportReportsToExcel()"><i
                    class="fas fa-file-excel"></i>
                  Excel</button>
                <button class="btn-action btn-primary" onclick="exportReportsToPDF()"><i class="fas fa-file-pdf"></i>
                  PDF</button>
              </div>
            </div>
            <div class="card-body">
              <div class="preview-stats" id="reports-summary-stats">
                <div class="stat-card stat-cyan" style="padding:14px 18px;">
                  <div class="value" style="font-size:28px;">-</div>
                  <div class="label">إجمالي المحاضرات</div>
                </div>
                <div class="stat-card stat-red" style="padding:14px 18px;">
                  <div class="value" style="font-size:28px;color:var(--accent-red);">-%</div>
                  <div class="label">نسبة الغياب</div>
                </div>
                <div class="stat-card stat-green" style="padding:14px 18px;">
                  <div class="value" style="font-size:28px;">-%</div>
                  <div class="label">نسبة الحضور</div>
                </div>
                <div class="stat-card stat-purple" style="padding:14px 18px;">
                  <div class="value" style="font-size:28px;">-</div>
                  <div class="label">عدد الطلاب</div>
                </div>
              </div>
              <div class="table-wrap" id="reports-table-container">
                <table>
                  <thead>
                    <tr>
                      <th>الطالب</th>
                      <th>حاضر</th>
                      <th>غائب</th>
                      <th>نسبة الحضور</th>
                    </tr>
                  </thead>
                  <tbody id="reports-tbody">
                    <tr>
                      <td colspan="4" style="text-align:center;padding:20px;color:var(--text-muted);"><i
                          class="fas fa-spinner fa-spin"></i> جاري التحميل...</td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>

      </main>
    </div>
  </div>

  <!-- ===================== STUDENT DASHBOARD ===================== -->
  <div id="student-page" style="display:none;">
    <div class="student-layout">
      <aside class="student-sidebar">
        <!-- ✅ Logo with actual image -->
        <div class="sidebar-logo">
          <img src="/static/uploads/logo.png" alt="Logo"
            style="width:36px;height:36px;border-radius:10px;object-fit:contain;">
          <span data-ar="مشرف" data-en="Mushref">مشرف</span>
        </div>
        <div class="nav-section">
          <div class="nav-label" data-ar="الرئيسية" data-en="Main">الرئيسية</div>
          <div class="nav-item active" onclick="showStudentPage('s-overview', this)">
            <i class="fas fa-house"></i> <span data-ar="الرئيسية" data-en="Home">الرئيسية</span>
          </div>
          <div class="nav-item" onclick="showStudentPage('s-gate-attendance', this)">
            <i class="fas fa-door-open"></i> <span data-ar="حضوري في الجامعة" data-en="Gate Attendance">حضوري في
              الجامعة</span>
          </div>
          <div class="nav-item" onclick="showStudentPage('s-drive', this)">
            <i class="fas fa-folder-open"></i> <span data-ar="المواد الأكاديمية" data-en="Academic Drive">المواد
              الأكاديمية</span>
          </div>
        </div>
        <div class="sidebar-bottom">
          <div class="user-card" onclick="openStudentProfileModal()" style="cursor:pointer;">
            <div class="user-avatar" id="student-sidebar-avatar"
              style="background:linear-gradient(135deg,var(--accent-green),var(--accent-cyan));color:var(--bg-primary);">
            </div>
            <div class="user-info">
              <div class="name" id="student-sidebar-name"></div>
              <div class="role" style="color:var(--accent-green);" data-ar="طالب" data-en="Student">طالب</div>
            </div>
          </div>
        </div>
      </aside>
      <main class="student-main">
        <div class="student-topbar">
          <span style="font-size:18px;font-weight:800;" id="student-page-title" data-ar="نظرة عامة"
            data-en="Overview">نظرة عامة</span>
          <div style="display:flex;align-items:center;gap:12px;">
            <div class="live-badge">
              <div class="live-dot"></div> <span data-ar="النظام نشط" data-en="System Active">النظام نشط</span>
            </div>
            <!-- ⚙️ Settings gear with dropdown -->
            <div class="topbar-settings-wrap" style="position:relative;">
              <button class="theme-toggle-btn" onclick="toggleStudentSettingsDropdown(event)" id="student-settings-gear"
                title="الإعدادات">
                <i class="fas fa-cog"></i>
              </button>
              <div class="student-settings-dropdown" id="student-settings-dropdown">
                <div class="ssd-item" onclick="toggleTheme(); toggleStudentSettingsDropdown(event);">
                  <i class="fas fa-moon" id="ssd-theme-icon"></i>
                  <span id="doc-theme-text">الوضع النهاري</span>
                </div>
                <div class="ssd-item" onclick="toggleStudentLang()">
                  <i class="fas fa-globe"></i>
                  <span id="ssd-lang-text" data-ar="English" data-en="العربية">English</span>
                </div>
                <div class="ssd-divider"></div>
                <div class="ssd-item ssd-logout" onclick="doLogout()">
                  <i class="fas fa-right-from-bracket"></i>
                  <span data-ar="تسجيل خروج" data-en="Logout">تسجيل خروج</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Student Overview -->
        <div class="student-page active" id="page-s-overview">
          <div class="profile-banner">
            <div class="profile-avatar-lg"></div>
            <div class="profile-info">
              <h2></h2>
              <p>الذكاء الاصطناعي (AI) · الفرقة الثانية · <span id="student-uid-display"></span></p>
            </div>

          </div>
          <div style="margin-bottom:16px;">
            <h3 style="font-size:15px;font-weight:800;margin-bottom:14px;" data-ar="مواد هذا الفصل"
              data-en="This Semester's Subjects">مواد هذا الفصل</h3>
            <div class="subjects-grid"></div>
          </div>



        </div>

        <!-- Academic Dashboard (Subject Cards) -->
        <div class="student-page" id="page-s-academic">
          <div class="academic-header">
            <h2 data-ar="لوحة التحكم الأكاديمية" data-en="Academic Dashboard">لوحة التحكم الأكاديمية</h2>
            <p data-ar="اختر مادة لعرض التفاصيل والدرجات والحضور"
              data-en="Select a subject to view details, grades, and attendance">اختر مادة لعرض التفاصيل والدرجات
              والحضور</p>
          </div>
          <div class="subjects-grid" id="academic-subjects-grid">
            <!-- Dynamic Subject Cards with Quick Stats -->
          </div>
        </div>

        <!-- Super Subject Page -->
        <div class="student-page" id="page-s-subject-detail">
          <div class="subject-detail-container">
            <!-- Smart Header -->
            <div class="subject-header-glass">
              <div class="subject-header-main">
                <button class="back-btn" onclick="showStudentPage('s-academic')">
                  <i class="fas fa-arrow-right"></i>
                </button>
                <div class="subject-title-info">
                  <h1 id="detail-subject-name">اسم المادة</h1>
                  <p id="detail-subject-doctor">د. محمد أحمد</p>
                </div>
                <div class="subject-header-stats">
                  <div class="completion-circle" id="subject-completion-circle">
                    <svg viewBox="0 0 36 36" class="circular-chart">
                      <path class="circle-bg"
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                      <path class="circle" stroke-dasharray="0, 100"
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                      <text x="18" y="20.35" class="percentage">0%</text>
                    </svg>
                    <span data-ar="إكمال المادة" data-en="Completion">إكمال المادة</span>
                  </div>
                  <div class="time-tracker">
                    <i class="fas fa-stopwatch"></i>
                    <div class="time-val" id="subject-time-spent">00:00</div>
                    <span data-ar="الوقت المستغرق" data-en="Time Spent">الوقت المستغرق</span>
                  </div>
                </div>
              </div>
            </div>

            <div class="subject-content-grid">
              <!-- Left Column: Attendance & Grades -->
              <div class="subject-col-left">
                <!-- Attendance Section -->
                <div class="card attendance-card">
                  <div class="card-header">
                    <span class="card-title" data-ar="سجل الحضور (أسابيع 1-14)" data-en="Attendance (Weeks 1-14)">سجل
                      الحضور (أسابيع 1-14)</span>
                  </div>
                  <div class="card-body">
                    <div class="weeks-grid-14" id="detail-attendance-grid">
                      <!-- 1-14 Grid -->
                    </div>
                    <div class="attendance-smart-summary">
                      <div class="sum-item">
                        <span class="val" id="detail-present-count">0</span>
                        <span class="lbl" data-ar="حضور" data-en="Present">حضور</span>
                      </div>
                      <div class="sum-item">
                        <span class="val" id="detail-absent-count">0</span>
                        <span class="lbl" data-ar="غياب" data-en="Absent">غياب</span>
                      </div>
                      <div class="sum-trend" id="detail-attendance-trend">
                        <i class="fas fa-arrow-up"></i>
                        <span>0%</span>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- Grades Section -->
                <div class="card grades-card">
                  <div class="card-header">
                    <span class="card-title" data-ar="توزيع الدرجات والمخاطر" data-en="Grades & Risk Analysis">توزيع
                      الدرجات والمخاطر</span>
                  </div>
                  <div class="card-body">
                    <div class="grades-risk-system">
                      <div class="grade-row">
                        <span data-ar="أعمال السنة والحضور" data-en="Attendance & Year Work">أعمال السنة والحضور</span>
                        <span class="grade-val" id="grade-attendance">0/10</span>
                      </div>
                      <div class="grade-row">
                        <span data-ar="الميدتيرم" data-en="Midterm">الميدتيرم</span>
                        <span class="grade-val" id="grade-midterm">0/20</span>
                      </div>
                      <div class="grade-row">
                        <span data-ar="اختبارات قصيرة (Quizzes)" data-en="Quizzes">اختبارات قصيرة (Quizzes)</span>
                        <span class="grade-val" id="grade-quizzes">0/10</span>
                      </div>
                      <div class="grade-row">
                        <span data-ar="عملي / مشروع" data-en="Practical / Project">عملي / مشروع</span>
                        <span class="grade-val" id="grade-practical">0/10</span>
                      </div>
                      <div class="grade-row">
                        <span data-ar="بونص / مينص" data-en="Bonus / Minus">بونص / مينص</span>
                        <span class="grade-val" id="grade-bonus">0</span>
                      </div>
                      <div class="grade-row total-row">
                        <span data-ar="المجموع الحالي" data-en="Current Total">المجموع الحالي</span>
                        <span class="grade-val" id="grade-total">0/50</span>
                      </div>

                      <div id="grade-risk-predictor" class="risk-predictor">
                        <i class="fas fa-triangle-exclamation"></i>
                        <span data-ar="تحليل المخاطر: آمن حالياً" data-en="Risk Analysis: Currently Safe">تحليل المخاطر:
                          آمن حالياً</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Right Column: Materials & Exams -->
              <div class="subject-col-right">
                <!-- Materials Section -->
                <div class="card materials-card">
                  <div class="card-header">
                    <span class="card-title" data-ar="المصادر التعليمية" data-en="Learning Materials">المصادر
                      التعليمية</span>
                    <div class="material-progress-text"><span id="material-progress-pct">0</span>%</div>
                  </div>
                  <div class="card-body">
                    <div class="material-progress-bar">
                      <div class="fill" id="material-progress-fill" style="width:0%"></div>
                    </div>
                    <div class="materials-list" id="detail-materials-list">
                      <!-- Items -->
                    </div>
                  </div>
                </div>

                <!-- Exams Section -->
                <div class="card exams-card">
                  <div class="card-header">
                    <span class="card-title" data-ar="الاختبارات والتقييم" data-en="Exams & Assessment">الاختبارات
                      والتقييم</span>
                  </div>
                  <div class="card-body">
                    <div class="exams-list" id="detail-exams-list">
                      <!-- Exams -->
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- =============== PAGE: GATE ATTENDANCE =============== -->
        <div class="student-page" id="page-s-gate-attendance">
          <div id="gate-attendance-root" style="padding:0 0.5rem;">
            <div style="text-align:center;padding:40px 20px;color:var(--text-muted);">
              <i class="fas fa-spinner fa-spin" style="font-size:24px;margin-bottom:10px;display:block;"></i>
              <span>جاري تحميل سجل الحضور...</span>
            </div>
          </div>
        </div>
        <!-- END PAGE: GATE ATTENDANCE -->

        <!-- =============== PAGE: STUDENT ACADEMIC DRIVE =============== -->
        <div class="student-page" id="page-s-drive">
          <div class="card" style="margin-bottom:20px;">
            <div class="card-header">
              <span class="card-title" data-ar="المادة" data-en="Subject"><i class="fas fa-book"></i> المادة</span>
              <select class="filter-select" id="s-drive-subject-filter" onchange="loadStudentDriveData(this.value)">
                <option value="">اختر المادة</option>
              </select>
            </div>
          </div>

          <div id="s-drive-content-wrapper"
            style="display:none; grid-template-columns:repeat(auto-fit, minmax(400px, 1fr)); gap:20px;">
            <!-- Section 1: Materials -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-file-pdf"></i> المواد التعليمية</span>
              </div>
              <div class="card-body">
                <div id="s-drive-materials-list"
                  style="max-height:300px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 2: Videos -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-video"></i> الفيديوهات</span>
              </div>
              <div class="card-body">
                <div id="s-drive-videos-list"
                  style="max-height:300px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 3: Exams -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-file-signature"></i> الامتحانات والمراجعات</span>
              </div>
              <div class="card-body">
                <div id="s-drive-exams-list"
                  style="max-height:300px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>

            <!-- Section 4: Announcements -->
            <div class="card">
              <div class="card-header">
                <span class="card-title"><i class="fas fa-bullhorn"></i> الإعلانات</span>
              </div>
              <div class="card-body">
                <div id="s-drive-announcements-list"
                  style="max-height:300px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding-right:5px;">
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- END PAGE: STUDENT ACADEMIC DRIVE -->

      </main>
    </div>
  </div>

  <!-- =============== MODAL: إضافة / تعديل طالب =============== -->
  <div id="student-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.65);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);z-index:9999;align-items:center;justify-content:center;">
    <div
      style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.15);backdrop-filter:blur(24px) saturate(160%);-webkit-backdrop-filter:blur(24px) saturate(160%);border-radius:20px;padding:36px 32px;width:480px;max-width:95vw;direction:rtl;box-shadow:0 0 0 1px rgba(255,255,255,0.05) inset,0 12px 40px rgba(0,0,0,0.6),0 0 40px rgba(0,212,255,0.07);position:relative;overflow:hidden;">
      <div
        style="position:absolute;top:0;left:15%;right:15%;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.3),transparent);">
      </div>
      <h3 id="modal-title"
        style="font-size:18px;font-weight:800;margin-bottom:24px;background:linear-gradient(135deg,var(--accent-cyan),#fff);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;">
        إضافة طالب</h3>
      <input type="hidden" id="modal-student-id">
      <div style="margin-bottom:16px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:7px;text-transform:uppercase;letter-spacing:.4px;">الاسم
          الكامل *</label>
        <input id="modal-name" type="text"
          style="width:100%;padding:12px 14px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:10px;color:var(--text-primary);font-family:Cairo;font-size:14px;box-sizing:border-box;outline:none;transition:all .3s;"
          placeholder="أدخل الاسم الكامل">
      </div>
      <div style="margin-bottom:16px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:7px;text-transform:uppercase;letter-spacing:.4px;">البريد
          الإلكتروني *</label>
        <input id="modal-email" type="email"
          style="width:100%;padding:12px 14px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:10px;color:var(--text-primary);font-family:Cairo;font-size:14px;box-sizing:border-box;outline:none;transition:all .3s;"
          placeholder="example@ai.znu.edu.eg">
      </div>
      <div style="margin-bottom:16px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:7px;text-transform:uppercase;letter-spacing:.4px;">صورة
          الطالب</label>
        <input id="modal-photo" type="file" accept="image/*"
          style="width:100%;padding:12px 14px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:10px;color:var(--text-secondary);font-family:Cairo;font-size:13px;box-sizing:border-box;outline:none;">
      </div>
      <div style="margin-bottom:16px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:7px;text-transform:uppercase;letter-spacing:.4px;">NFC
          UID (اختياري)</label>
        <input id="modal-nfc" type="text"
          style="width:100%;padding:12px 14px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:10px;color:var(--text-primary);font-family:Cairo;font-size:14px;box-sizing:border-box;outline:none;transition:all .3s;"
          placeholder="مثال: A1B2C3D4">
      </div>
      <div id="modal-password-row" style="margin-bottom:26px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:7px;text-transform:uppercase;letter-spacing:.4px;">كلمة
          المرور (افتراضي: 123)</label>
        <input id="modal-password" type="text"
          style="width:100%;padding:12px 14px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:10px;color:var(--text-primary);font-family:Cairo;font-size:14px;box-sizing:border-box;outline:none;transition:all .3s;"
          placeholder="123">
      </div>
      <div style="display:flex;gap:12px;justify-content:flex-end;">
        <button onclick="closeStudentModal()"
          style="padding:10px 24px;border:1px solid rgba(255,255,255,0.12);background:rgba(255,255,255,0.05);color:var(--text-secondary);border-radius:9px;cursor:pointer;font-family:Cairo;font-size:13px;font-weight:600;transition:all .2s;">إلغاء</button>
        <button onclick="saveStudent()"
          style="padding:10px 28px;background:linear-gradient(135deg,var(--accent-cyan),#0095bb);color:#020d1a;border:none;border-radius:9px;cursor:pointer;font-family:Cairo;font-weight:800;font-size:13px;box-shadow:0 0 14px rgba(0,212,255,0.35);transition:all .25s;"
          id="modal-save-btn">حفظ</button>
      </div>
    </div>
  </div>

  <!-- =============== MODAL: Doctor Profile =============== -->
  <div id="doctor-profile-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.65);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);z-index:9999;align-items:center;justify-content:center;">
    <div
      style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.15);backdrop-filter:blur(24px) saturate(160%);-webkit-backdrop-filter:blur(24px) saturate(160%);border-radius:20px;padding:36px 32px;width:480px;max-width:95vw;direction:rtl;box-shadow:0 0 0 1px rgba(255,255,255,0.05) inset,0 12px 40px rgba(0,0,0,0.6);position:relative;overflow:hidden;">
      <div
        style="position:absolute;top:0;left:15%;right:15%;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.3),transparent);">
      </div>
      <h3
        style="font-size:18px;font-weight:800;margin-bottom:24px;background:linear-gradient(135deg,var(--accent-cyan),#fff);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;">
        <i class="fas fa-user-tie"></i> الملف الشخصي
      </h3>
      <div style="text-align:center;margin-bottom:20px;">
        <div id="profile-photo-preview"
          style="width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,var(--accent-cyan),var(--accent-purple));display:inline-flex;align-items:center;justify-content:center;font-size:28px;font-weight:900;color:white;margin-bottom:10px;overflow:hidden;">
        </div>
        <div>
          <label style="cursor:pointer;color:var(--accent-cyan);font-size:13px;font-weight:700;">
            <i class="fas fa-camera"></i> تغيير الصورة
            <input type="file" id="profile-photo-input" accept="image/*" style="display:none;"
              onchange="uploadDoctorPhoto(this)">
          </label>
        </div>
      </div>
      <div style="margin-bottom:14px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;">الاسم</label>
        <div id="profile-name" style="font-size:16px;font-weight:700;color:var(--text-primary);padding:8px 0;"></div>
      </div>
      <div style="margin-bottom:14px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;">البريد
          الإلكتروني</label>
        <div id="profile-email" style="font-size:14px;color:var(--text-secondary);padding:8px 0;"></div>
      </div>
      <div style="margin-bottom:20px;">
        <label
          style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;">المواد</label>
        <div id="profile-subjects" style="font-size:14px;color:var(--accent-cyan);padding:8px 0;"></div>
      </div>
      <div style="text-align:center;">
        <button onclick="closeDoctorProfile()"
          style="padding:10px 32px;border:1px solid rgba(255,255,255,0.12);background:rgba(255,255,255,0.05);color:var(--text-secondary);border-radius:9px;cursor:pointer;font-family:Cairo;font-size:13px;font-weight:600;">إغلاق</button>
      </div>
    </div>
  </div>

  <!-- =============== MODAL: Student Profile =============== -->
  <div id="student-profile-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.65);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);z-index:10000;align-items:center;justify-content:center;">
    <div
      style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.15);backdrop-filter:blur(24px) saturate(160%);-webkit-backdrop-filter:blur(24px) saturate(160%);border-radius:20px;padding:36px 32px;width:420px;max-width:95vw;direction:rtl;box-shadow:0 0 0 1px rgba(255,255,255,0.05) inset,0 12px 40px rgba(0,0,0,0.6),0 0 40px rgba(0,212,255,0.07);position:relative;overflow:hidden;">
      <div
        style="position:absolute;top:0;left:15%;right:15%;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.3),transparent);">
      </div>
      <h3
        style="font-size:18px;font-weight:800;margin-bottom:24px;background:linear-gradient(135deg,var(--accent-cyan),#fff);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;">
        <i class="fas fa-user" style="-webkit-text-fill-color:var(--accent-cyan);"></i> <span data-ar="الملف الشخصي"
          data-en="My Profile">الملف الشخصي</span>
      </h3>

      <!-- Avatar -->
      <div style="text-align:center;margin-bottom:20px;">
        <div id="spm-avatar"
          style="width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,var(--accent-green),var(--accent-cyan));display:inline-flex;align-items:center;justify-content:center;font-size:28px;font-weight:900;color:var(--bg-primary);margin-bottom:10px;overflow:hidden;border:3px solid rgba(255,255,255,0.15);">
        </div>
        <div>
          <label style="cursor:pointer;color:var(--accent-cyan);font-size:13px;font-weight:700;">
            <i class="fas fa-camera"></i> <span data-ar="تغيير الصورة" data-en="Change Photo">تغيير الصورة</span>
            <input type="file" id="spm-photo-input" accept="image/*" style="display:none;"
              onchange="uploadStudentPhoto(this)">
          </label>
        </div>
      </div>

      <!-- Info Fields -->
      <div style="margin-bottom:14px;">
        <label style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;"
          data-ar="الاسم" data-en="Name">الاسم</label>
        <div id="spm-name" style="font-size:16px;font-weight:700;color:var(--text-primary);padding:8px 0;"></div>
      </div>
      <div style="margin-bottom:14px;">
        <label style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;"
          data-ar="البريد الإلكتروني" data-en="Email">البريد الإلكتروني</label>
        <div id="spm-email" style="font-size:14px;color:var(--text-secondary);padding:8px 0;"></div>
      </div>
      <div style="margin-bottom:20px;">
        <label style="font-size:11px;font-weight:700;color:var(--text-secondary);display:block;margin-bottom:5px;"
          data-ar="NFC UID" data-en="NFC UID">NFC UID</label>
        <div id="spm-nfc"
          style="font-size:14px;color:var(--accent-cyan);padding:8px 0;font-family:monospace;letter-spacing:1px;"></div>
      </div>

      <div style="text-align:center;">
        <button onclick="closeStudentProfileModal()"
          style="padding:10px 32px;border:1px solid rgba(255,255,255,0.12);background:rgba(255,255,255,0.05);color:var(--text-secondary);border-radius:9px;cursor:pointer;font-family:Cairo;font-size:13px;font-weight:600;transition:all .2s;">
          <span data-ar="إغلاق" data-en="Close">إغلاق</span>
        </button>
      </div>
    </div>
  </div>



  <!-- ===================== FORGET PASSWORD MODAL ===================== -->
  <div id="forgot-password-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);z-index:9999;align-items:center;justify-content:center;">
    <div class="forgot-modal-card">
      <!-- Top accent line -->
      <div
        style="position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent 5%,var(--accent-cyan) 30%,var(--accent-purple) 70%,transparent 95%);opacity:0.8;">
      </div>

      <!-- Close button -->
      <button onclick="closeForgotPassword()" class="forgot-close-btn">
        <i class="fas fa-times"></i>
      </button>

      <!-- ========== STEP 1: Enter Email & Choose Method ========== -->
      <div id="forgot-step-1" class="forgot-step active">
        <div style="text-align:center;margin-bottom:24px;">
          <div class="forgot-icon-circle" style="background:rgba(34,211,238,0.12);border-color:rgba(34,211,238,0.3);">
            <i class="fas fa-lock-open" style="color:var(--accent-cyan);font-size:24px;"></i>
          </div>
          <h3 class="forgot-title" data-ar="استعادة كلمة المرور" data-en="Reset Password">استعادة كلمة المرور</h3>
          <p class="forgot-subtitle" data-ar="أدخل بريدك الإلكتروني واختر طريقة إرسال رمز التحقق"
            data-en="Enter your email and choose how to receive the verification code">أدخل بريدك الإلكتروني واختر طريقة
            إرسال رمز التحقق</p>
        </div>

        <!-- Email Input -->
        <div style="margin-bottom:16px;">
          <label class="forgot-label" data-ar="البريد الإلكتروني" data-en="Email">البريد الإلكتروني</label>
          <div class="forgot-input-wrap">
            <input type="email" id="forgot-email" class="forgot-input" placeholder="example@ai.znu.edu.eg"
              data-placeholder-ar="example@ai.znu.edu.eg" data-placeholder-en="example@ai.znu.edu.eg">
            <i class="fas fa-envelope"></i>
          </div>
        </div>

        <!-- OTP Delivery Method -->
        <div style="margin-bottom:20px;">
          <label class="forgot-label" data-ar="طريقة إرسال رمز التحقق" data-en="OTP Delivery Method">طريقة إرسال رمز
            التحقق</label>
          <div class="otp-method-grid">
            <label class="otp-method-card selected" onclick="selectOTPMethod('email')">
              <input type="radio" name="otp_method" value="email" checked style="display:none;">
              <div class="otp-method-icon" style="background:rgba(34,211,238,0.12);">
                <i class="fas fa-envelope" style="color:var(--accent-cyan);"></i>
              </div>
              <div class="otp-method-name" data-ar="بريد إلكتروني" data-en="Email">بريد إلكتروني</div>
              <div class="otp-method-desc">✉️</div>
            </label>
            <label class="otp-method-card" onclick="selectOTPMethod('sms')">
              <input type="radio" name="otp_method" value="sms" style="display:none;">
              <div class="otp-method-icon" style="background:rgba(52,211,153,0.12);">
                <i class="fas fa-comment-sms" style="color:var(--accent-green);"></i>
              </div>
              <div class="otp-method-name" data-ar="رسالة SMS" data-en="SMS">رسالة SMS</div>
              <div class="otp-method-desc">📱</div>
            </label>
            <label class="otp-method-card" onclick="selectOTPMethod('whatsapp')">
              <input type="radio" name="otp_method" value="whatsapp" style="display:none;">
              <div class="otp-method-icon" style="background:rgba(37,211,102,0.12);">
                <i class="fab fa-whatsapp" style="color:#25d366;"></i>
              </div>
              <div class="otp-method-name" data-ar="واتساب" data-en="WhatsApp">واتساب</div>
              <div class="otp-method-desc">💬</div>
            </label>
          </div>
        </div>

        <!-- Phone Input (hidden by default, shown for SMS/WhatsApp) -->
        <div id="forgot-phone-row" style="margin-bottom:18px;display:none;">
          <label class="forgot-label" data-ar="رقم الهاتف" data-en="Phone Number">رقم الهاتف</label>
          <div class="forgot-input-wrap">
            <input type="tel" id="forgot-phone" class="forgot-input" placeholder="+201234567890" dir="ltr"
              style="text-align:left;">
            <i class="fas fa-phone"></i>
          </div>
        </div>

        <button class="forgot-btn-primary" id="forgot-send-btn" onclick="sendOTP()">
          <i class="fas fa-paper-plane"></i>
          <span data-ar="إرسال رمز التحقق" data-en="Send Verification Code">إرسال رمز التحقق</span>
        </button>
      </div>

      <!-- ========== STEP 2: Enter OTP ========== -->
      <div id="forgot-step-2" class="forgot-step">
        <div style="text-align:center;margin-bottom:24px;">
          <div class="forgot-icon-circle" style="background:rgba(167,139,250,0.12);border-color:rgba(167,139,250,0.3);">
            <i class="fas fa-shield-halved" style="color:var(--accent-purple);font-size:24px;"></i>
          </div>
          <h3 class="forgot-title" data-ar="أدخل رمز التحقق" data-en="Enter Verification Code">أدخل رمز التحقق</h3>
          <p class="forgot-subtitle" id="forgot-step2-desc">تم إرسال رمز مكون من 6 أرقام</p>
        </div>

        <!-- OTP Input Boxes -->
        <div class="otp-input-container">
          <input type="text" maxlength="1" class="otp-box" data-index="0" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
          <input type="text" maxlength="1" class="otp-box" data-index="1" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
          <input type="text" maxlength="1" class="otp-box" data-index="2" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
          <div class="otp-separator">—</div>
          <input type="text" maxlength="1" class="otp-box" data-index="3" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
          <input type="text" maxlength="1" class="otp-box" data-index="4" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
          <input type="text" maxlength="1" class="otp-box" data-index="5" oninput="otpInputHandler(this)"
            onkeydown="otpKeyHandler(event, this)" autocomplete="off">
        </div>

        <!-- Timer & Resend -->
        <div style="text-align:center;margin:16px 0;">
          <span id="otp-timer" style="color:var(--text-secondary);font-size:13px;">
            <i class="fas fa-clock"></i> صالح لمدة <span id="otp-countdown">5:00</span>
          </span>
        </div>

        <button class="forgot-btn-primary" id="forgot-verify-btn" onclick="verifyOTP()">
          <i class="fas fa-check-circle"></i>
          <span data-ar="تحقق من الرمز" data-en="Verify Code">تحقق من الرمز</span>
        </button>

        <div style="text-align:center;margin-top:14px;">
          <button onclick="resendOTP()"
            style="background:none;border:none;color:var(--accent-cyan);font-family:Cairo;font-size:13px;font-weight:700;cursor:pointer;"
            id="resend-otp-btn" disabled>
            <i class="fas fa-redo"></i>
            <span data-ar="إعادة إرسال الرمز" data-en="Resend Code">إعادة إرسال الرمز</span>
          </button>
        </div>
      </div>

      <!-- ========== STEP 3: New Password ========== -->
      <div id="forgot-step-3" class="forgot-step">
        <div style="text-align:center;margin-bottom:24px;">
          <div class="forgot-icon-circle" style="background:rgba(52,211,153,0.12);border-color:rgba(52,211,153,0.3);">
            <i class="fas fa-key" style="color:var(--accent-green);font-size:24px;"></i>
          </div>
          <h3 class="forgot-title" data-ar="كلمة مرور جديدة" data-en="New Password">كلمة مرور جديدة</h3>
          <p class="forgot-subtitle" data-ar="أدخل كلمة المرور الجديدة لحسابك"
            data-en="Enter your new account password">أدخل كلمة المرور الجديدة لحسابك</p>
        </div>

        <div style="margin-bottom:16px;">
          <label class="forgot-label" data-ar="كلمة المرور الجديدة" data-en="New Password">كلمة المرور الجديدة</label>
          <div class="forgot-input-wrap">
            <input type="password" id="forgot-new-password" class="forgot-input"
              data-placeholder-ar="أدخل كلمة المرور الجديدة" data-placeholder-en="Enter new password"
              placeholder="أدخل كلمة المرور الجديدة">
            <i class="fas fa-lock"></i>
          </div>
        </div>

        <div style="margin-bottom:24px;">
          <label class="forgot-label" data-ar="تأكيد كلمة المرور" data-en="Confirm Password">تأكيد كلمة المرور</label>
          <div class="forgot-input-wrap">
            <input type="password" id="forgot-confirm-password" class="forgot-input"
              data-placeholder-ar="أعد إدخال كلمة المرور" data-placeholder-en="Re-enter password"
              placeholder="أعد إدخال كلمة المرور">
            <i class="fas fa-lock"></i>
          </div>
        </div>

        <button class="forgot-btn-primary" id="forgot-reset-btn" onclick="doResetPassword()"
          style="background:linear-gradient(135deg,var(--accent-green),#0a9b69);">
          <i class="fas fa-check"></i>
          <span data-ar="تغيير كلمة المرور" data-en="Change Password">تغيير كلمة المرور</span>
        </button>
      </div>

      <!-- ========== STEP 4: Success ========== -->
      <div id="forgot-step-4" class="forgot-step">
        <div style="text-align:center;padding:20px 0;">
          <div class="forgot-icon-circle"
            style="background:rgba(52,211,153,0.12);border-color:rgba(52,211,153,0.3);width:80px;height:80px;">
            <i class="fas fa-check-circle" style="color:var(--accent-green);font-size:36px;"></i>
          </div>
          <h3 class="forgot-title" style="color:var(--accent-green);" data-ar="تم بنجاح!" data-en="Success!">تم بنجاح!
          </h3>
          <p class="forgot-subtitle" data-ar="تم تغيير كلمة المرور. يمكنك الآن تسجيل الدخول بكلمة المرور الجديدة."
            data-en="Password changed. You can now login with your new password.">تم تغيير كلمة المرور. يمكنك الآن تسجيل
            الدخول بكلمة المرور الجديدة.</p>

          <button class="forgot-btn-primary" onclick="closeForgotPassword()"
            style="margin-top:20px;background:linear-gradient(135deg,var(--accent-green),#0a9b69);">
            <i class="fas fa-arrow-right-to-bracket"></i>
            <span data-ar="العودة لتسجيل الدخول" data-en="Back to Login">العودة لتسجيل الدخول</span>
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- ===================== SESSION WARNING MODAL ===================== -->
  <div id="session-warning-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);z-index:9999;align-items:center;justify-content:center;">
    <div
      style="background:rgba(10,15,30,0.92);border:1px solid rgba(251,146,60,0.18);backdrop-filter:blur(28px);border-radius:22px;padding:30px;width:400px;max-width:90vw;direction:rtl;box-shadow:0 20px 60px rgba(0,0,0,0.7);text-align:center;">
      <div
        style="width:64px;height:64px;border-radius:50%;background:rgba(251,146,60,0.12);border:2px solid rgba(251,146,60,0.3);display:inline-flex;align-items:center;justify-content:center;margin-bottom:14px;">
        <i class="fas fa-exclamation-triangle" style="font-size:28px;color:var(--accent-orange);"></i>
      </div>
      <h3 style="font-size:18px;font-weight:900;margin-bottom:10px;">لبدء تسجيل الحضور، يرجى تحديد المادة الدراسية أولاً
      </h3>
      <div style="margin:20px 0;">
        <select id="modal-subject-select" class="filter-select" style="width:100%;padding:10px;">
          <option value="">اختر المادة</option>
        </select>
      </div>
      <div style="display:flex;gap:10px;justify-content:center;">
        <button onclick="closeWarningModal()"
          style="padding:10px 20px;border:1px solid rgba(255,255,255,0.12);background:rgba(255,255,255,0.05);color:var(--text-secondary);border-radius:10px;cursor:pointer;">إلغاء</button>
        <button onclick="confirmWarningStart()"
          style="padding:10px 20px;background:var(--accent-orange);color:#fff;border:none;border-radius:10px;cursor:pointer;font-weight:700;">تأكيد
          البدء</button>
      </div>
    </div>
  </div>

  <!-- ===================== ADMIN ATTENDANCE MODAL ===================== -->
  <div class="modal-overlay" id="admin-attendance-modal"
    style="display:none; align-items:center; justify-content:center; position:fixed; inset:0; background:rgba(0,0,0,.7); backdrop-filter:blur(8px); -webkit-backdrop-filter:blur(8px); z-index:9999;">
    <div class="modal-content"
      style="background:rgba(10,15,30,0.92); border:1px solid rgba(0,212,255,0.18); backdrop-filter:blur(28px); border-radius:22px; width:400px; max-width:90vw; padding:24px; direction:rtl; box-shadow:0 20px 60px rgba(0,0,0,0.7);">
      <h2 style="margin-top: 0; color: var(--text-primary);"><i class="fas fa-stamp"
          style="color: var(--accent-cyan);"></i> تسجيل حضور إداري</h2>
      <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 20px;">
        سيتم تسجيل حضور إداري (بعذر) لجميع الطلاب المسجلين في هذه المادة.
      </p>

      <div style="margin-bottom: 16px;">
        <label style="display: block; margin-bottom: 8px; color: var(--text-primary);">السبب:</label>
        <select id="admin-attendance-reason" class="input-field" onchange="toggleAdminReasonInput()"
          style="width: 100%; padding: 10px; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.1); color: var(--text-primary); border-radius: 8px;">
          <option value="Midterm" style="background: #0d1435;">Midterm (ميدتيرم)</option>
          <option value="ظرف طارئ" style="background: #0d1435;">ظرف طارئ</option>
          <option value="إجازة" style="background: #0d1435;">إجازة</option>
          <option value="أخرى" style="background: #0d1435;">أخرى...</option>
        </select>
      </div>

      <div id="admin-attendance-custom-reason" style="display: none; margin-bottom: 20px;">
        <label style="display: block; margin-bottom: 8px; color: var(--text-primary);">سبب آخر:</label>
        <input type="text" id="admin-attendance-custom-input" class="input-field" placeholder="اكتب السبب..."
          style="width: 100%; padding: 10px; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.1); color: var(--text-primary); border-radius: 8px;">
      </div>

      <div style="display: flex; gap: 12px; justify-content: flex-end; margin-top: 24px;">
        <button class="btn-action"
          style="background: rgba(255,255,255,0.05); color: var(--text-secondary); border: 1px solid rgba(255,255,255,0.12);"
          onclick="closeAdminAttendanceModal()">إلغاء</button>
        <button class="btn-action" style="background: var(--accent-cyan); color: #000; border: none; font-weight: 700;"
          onclick="submitAdminAttendance()">تسجيل للجميع</button>
      </div>
    </div>
  </div>

  <!-- ===================== AT RISK MODAL ===================== -->
  <div id="at-risk-modal"
    style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);z-index:9999;align-items:center;justify-content:center;">
    <div
      style="background:rgba(10,15,30,0.92);border:1px solid rgba(244,63,94,0.18);backdrop-filter:blur(28px);border-radius:22px;padding:30px;width:600px;max-width:90vw;direction:rtl;box-shadow:0 20px 60px rgba(0,0,0,0.7);">

      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 20px;">
        <div style="display:flex; align-items:center; gap: 12px;">
          <div
            style="width:48px;height:48px;border-radius:50%;background:rgba(244,63,94,0.12);border:2px solid rgba(244,63,94,0.3);display:inline-flex;align-items:center;justify-content:center;">
            <i class="fas fa-triangle-exclamation" style="font-size:20px;color:var(--accent-red);"></i>
          </div>
          <h3 style="font-size:18px;font-weight:900;" data-ar="قائمة الطلاب في خطر" data-en="At-Risk Students List">
            قائمة الطلاب في خطر</h3>
        </div>
        <button onclick="closeAtRiskModal()"
          style="background:none;border:none;color:var(--text-secondary);font-size:24px;cursor:pointer;">&times;</button>
      </div>

      <div style="margin-bottom: 20px;">
        <button class="btn-action btn-primary" onclick="exportAtRiskWord()"
          style="background:linear-gradient(135deg, #2b579a, #1a365d);">
          <i class="fas fa-file-word"></i> <span data-ar="تصدير Word" data-en="Export Word">تصدير Word</span>
        </button>
      </div>

      <div style="max-height: 350px; overflow-y: auto; padding-right: 5px;" class="custom-scrollbar">
        <table style="width: 100%; border-collapse: collapse; text-align: right;">
          <thead>
            <tr style="border-bottom: 1px solid rgba(255,255,255,0.1);">
              <th style="padding: 12px 10px; color: var(--text-secondary); font-size: 13px;" data-ar="اسم الطالب"
                data-en="Student Name">اسم الطالب</th>
              <th style="padding: 12px 10px; color: var(--text-secondary); font-size: 13px;" data-ar="الفرقة"
                data-en="Level">الفرقة</th>
              <th style="padding: 12px 10px; color: var(--text-secondary); font-size: 13px;"
                data-ar="مرات الغياب المتتالية" data-en="Consecutive Absences">مرات الغياب المتتالية</th>
            </tr>
          </thead>
          <tbody id="at-risk-tbody">
            <!-- Populated via JS -->
          </tbody>
        </table>
      </div>

    </div>
  </div>

  <script src="/static/js/core/api.js"></script>
  <script src="/static/app.js"></script>

</body>

</html>
```

## test_data.py
- **Description:** Source code and definitions for `test_data.py`.

```python
import mysql.connector
conn = mysql.connector.connect(host='localhost',user='root',password='',database='mushref_db')
conn.autocommit = True
c = conn.cursor()

c.execute("INSERT INTO sessions (subject_name, week_number, status, doctor_id) VALUES ('software engineering', 1, 'completed', 1)")
sid1 = c.lastrowid

c.execute("INSERT INTO sessions (subject_name, week_number, status, doctor_id) VALUES ('software engineering', 2, 'completed', 1)")
sid2 = c.lastrowid

c.execute("INSERT INTO attendance_records (student_id, session_id, status) VALUES (1, %s, 'present')", (sid1,))

print(f"Done! session1={sid1} session2={sid2}")
conn.close()
```

## tools/build_exe.bat
- **Description:** Source code and definitions for `tools/build_exe.bat`.

```batch
@echo off
REM ---- نظف أي بناء قديم ----
rmdir /s /q build
rmdir /s /q dist
del /q app.spec

REM ---- بناء exe شامل ----
REM عدّل هنا لو عندك فولدرات إضافية تحتاج تضمها
pyinstaller --onefile ^
--add-data "templates;templates" ^
--add-data "static;static" ^
app.py

echo.
echo === Finished building app.exe ===
pause
```


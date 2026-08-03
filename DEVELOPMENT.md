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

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

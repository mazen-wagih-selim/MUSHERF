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

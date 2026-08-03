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

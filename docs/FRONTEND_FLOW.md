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

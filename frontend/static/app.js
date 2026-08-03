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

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
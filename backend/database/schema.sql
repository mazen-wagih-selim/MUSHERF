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
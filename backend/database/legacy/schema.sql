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
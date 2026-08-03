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

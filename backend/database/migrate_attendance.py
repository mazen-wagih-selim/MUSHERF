"""
==========================================
Mushref System -- Attendance Table Migration
==========================================
SAFE MIGRATION — Adds the `attendance` table WITHOUT dropping existing data.

This script:
  1. Connects to local XAMPP MySQL (localhost, root, no password)
  2. Creates the `attendance` table if it doesn't already exist

Usage:
  python backend/database/migrate_attendance.py

⚠️ This is NON-DESTRUCTIVE — it will NOT drop any existing tables.
   Use this instead of migrate_db.py (which resets everything).

Last Updated: 2026-04-19
==========================================
"""

import mysql.connector
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ==========================================
# Configuration
# ==========================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db',
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci',
}


def run_migration():
    print("=" * 60)
    print("  Mushref System -- Attendance Table Migration")
    print("=" * 60)

    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print(f"[OK] Connected to MySQL at {DB_CONFIG['host']}")
    except mysql.connector.Error as e:
        print(f"[ERROR] Could not connect to MySQL: {e}")
        print("   Make sure XAMPP MySQL is running!")
        sys.exit(1)

    try:
        # Check if table already exists
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.tables 
            WHERE table_schema = 'mushref_db' AND table_name = 'attendance'
        """)
        exists = cursor.fetchone()[0]

        if exists:
            print("[INFO] Table 'attendance' already exists — skipping creation.")
            print("[OK] No changes needed.")
            return

        # Create the attendance table
        cursor.execute("""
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
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        conn.commit()
        print("[+] Table 'attendance' created successfully!")

        # Verify
        cursor.execute("DESCRIBE attendance")
        columns = cursor.fetchall()
        print(f"[OK] Table has {len(columns)} columns:")
        for col in columns:
            print(f"     - {col[0]} ({col[1]})")

    except mysql.connector.Error as e:
        print(f"[ERROR] Migration failed: {e}")
        conn.rollback()
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()
        print("[DONE] Database connection closed.")

    print("=" * 60)
    print("  [OK] Migration complete!")
    print("=" * 60)


if __name__ == "__main__":
    run_migration()

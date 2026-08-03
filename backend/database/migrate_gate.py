"""
Run once to create gate_attendance table and add card_id to students.
Usage: python backend/database/migrate_gate.py
       (run from the project root, i.e. mushref-system11-master/)
"""
import os, sys

try:
    import mysql.connector
except ImportError:
    os.system(f"{sys.executable} -m pip install mysql-connector-python")
    import mysql.connector

# Match the existing project's DB config (see models/attendance.py)
DB_CONFIG = {
    "host":     os.environ.get("DB_HOST",     "localhost"),
    "port":     int(os.environ.get("DB_PORT", 3306)),
    "user":     os.environ.get("DB_USER",     "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME",     "mushref_db"),
    "charset":  "utf8mb4",
}

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS gate_attendance (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    card_id      VARCHAR(50) NOT NULL,
    student_id   INT,
    student_name VARCHAR(100),
    entry_time   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    week_number  INT,
    day_name     VARCHAR(20),
    status       ENUM('valid', 'invalid') DEFAULT 'valid',
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE SET NULL
);
"""

# NOTE: students table uses full_name (not name) — match existing schema
ADD_CARD_COLUMN = """
ALTER TABLE students
    ADD COLUMN IF NOT EXISTS card_id VARCHAR(50) DEFAULT NULL,
    ADD UNIQUE INDEX IF NOT EXISTS idx_students_card_id (card_id);
"""

# Seed data: card_id → student full_name (matches students.full_name)
KNOWN_CARDS = [
    ("1816115419", "مازن وجيه عبد الله"),
    ("2538772696", "محمد احمد محمد الورداني"),
    ("1916560869", "عمر محمد احمد عبدالرحمن خلف"),
    ("2023424328", "مازن محمود زهران"),
    ("2014445896", "كريم محمود المغاوري عبدالرازق"),
    ("2136237019", "محمد احمد محمد عثمان امام"),
    ("2555954388", "يوسف محمود نصر السيد"),
]


def run():
    conn   = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("Creating gate_attendance table...")
    cursor.execute(CREATE_TABLE)

    print("Adding card_id column to students...")
    try:
        cursor.execute(ADD_CARD_COLUMN)
    except mysql.connector.Error as e:
        # Error 1060 = Duplicate column — safe to ignore
        if "1060" not in str(e):
            raise
        print("  card_id column already exists — skipping.")

    print("Linking card IDs to students by full_name...")
    linked = 0
    for card_id, full_name in KNOWN_CARDS:
        cursor.execute(
            "UPDATE students SET card_id = %s WHERE full_name = %s",
            (card_id, full_name)
        )
        if cursor.rowcount > 0:
            linked += 1

    conn.commit()
    cursor.close()
    conn.close()

    total = len(KNOWN_CARDS)
    print(f"[DONE] Gate migration complete - {linked}/{total} cards linked to students")


if __name__ == "__main__":
    run()

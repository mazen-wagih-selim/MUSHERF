import os, sys

try:
    import mysql.connector
except ImportError:
    os.system(f"{sys.executable} -m pip install mysql-connector-python")
    import mysql.connector

# Match the existing project's DB config
DB_CONFIG = {
    "host":     os.environ.get("DB_HOST",     "localhost"),
    "port":     int(os.environ.get("DB_PORT", 3306)),
    "user":     os.environ.get("DB_USER",     "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME",     "mushref_db"),
    "charset":  "utf8mb4",
}

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS gate_violations (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    student_id   INT,
    student_name VARCHAR(100),
    session_id   INT,
    attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE SET NULL
);
"""

def run():
    conn   = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    print("Creating gate_violations table...")
    cursor.execute(CREATE_TABLE)

    conn.commit()
    cursor.close()
    conn.close()

    print("[DONE] Gate violations migration complete")

if __name__ == "__main__":
    run()

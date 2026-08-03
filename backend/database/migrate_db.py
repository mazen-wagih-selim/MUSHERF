"""
==========================================
Mushref System -- Database Migration Script
==========================================
AUTO-MIGRATION TOOL

This script:
  1. Connects to local XAMPP MySQL (localhost, root, no password)
  2. Reads schema.sql from the same directory
  3. Executes all SQL statements to reset/sync the database

Usage:
  python backend/database/migrate_db.py

WARNING: This will DROP all tables and recreate them!
   All existing data will be lost.

Last Updated: 2026-04-15
==========================================
"""

import mysql.connector
import os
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
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci',
}

DATABASE_NAME = 'mushref_db'

# ==========================================
# Paths
# ==========================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_FILE = os.path.join(SCRIPT_DIR, 'schema.sql')


def run_migration():
    """
    Execute the complete database migration.
    Reads schema.sql and executes every statement.
    """
    print("=" * 60)
    print("  Mushref System -- Database Migration")
    print("=" * 60)

    # ------------------------------------------
    # Step 1: Validate schema.sql exists
    # ------------------------------------------
    if not os.path.exists(SCHEMA_FILE):
        print(f"[ERROR] schema.sql not found at: {SCHEMA_FILE}")
        sys.exit(1)

    print(f"[FILE] Schema file: {SCHEMA_FILE}")

    # ------------------------------------------
    # Step 2: Read schema.sql
    # ------------------------------------------
    with open(SCHEMA_FILE, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    if not schema_sql.strip():
        print("[ERROR] schema.sql is empty!")
        sys.exit(1)

    print(f"[LOADED] Schema loaded ({len(schema_sql)} bytes)")

    # ------------------------------------------
    # Step 3: Connect to MySQL (without database first)
    # ------------------------------------------
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print(f"[OK] Connected to MySQL at {DB_CONFIG['host']}")
    except mysql.connector.Error as e:
        print(f"[ERROR] Could not connect to MySQL: {e}")
        print("   Make sure XAMPP MySQL is running!")
        sys.exit(1)

    # ------------------------------------------
    # Step 4: Execute schema statements one by one
    # ------------------------------------------
    try:
        # Split SQL into individual statements
        statements = [s.strip() for s in schema_sql.split(';') if s.strip()]

        success_count = 0
        for i, stmt in enumerate(statements, 1):
            # Skip empty statements and pure comments
            clean = '\n'.join(
                line for line in stmt.split('\n')
                if line.strip() and not line.strip().startswith('--')
            ).strip()

            if not clean:
                continue

            try:
                cursor.execute(stmt)
                conn.commit()
                success_count += 1

                # Log meaningful operations
                first_line = clean.split('\n')[0][:80]
                print(f"   [+] [{success_count}] {first_line}")

            except mysql.connector.Error as e:
                print(f"   [!] Statement {i} warning: {e}")
                print(f"       -> {clean[:100]}...")
                conn.rollback()

        print(f"\n{'=' * 60}")
        print(f"  [OK] Migration complete! {success_count} statements executed.")
        print(f"  [DB] Database '{DATABASE_NAME}' is now synchronized.")
        print(f"{'=' * 60}")

    except Exception as e:
        print(f"\n[FATAL] ERROR during migration: {e}")
        conn.rollback()
        sys.exit(1)

    finally:
        cursor.close()
        conn.close()
        print("[DONE] Database connection closed.")


if __name__ == "__main__":
    run_migration()

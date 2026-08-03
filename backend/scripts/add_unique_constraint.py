"""
==========================================
Migration: Add UNIQUE constraint on attendance_records
==========================================
This script safely adds a UNIQUE KEY (student_id, session_id) 
to prevent duplicate attendance records.

BEFORE running this script:
  1. Check for existing duplicates (the script does this automatically)
  2. If duplicates exist, the script will clean them up first
  3. Then it adds the constraint

Usage: python scripts/add_unique_constraint.py
==========================================
"""

import mysql.connector
import os
import sys

def get_db():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        port=int(os.environ.get('DB_PORT', 3306)),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', ''),
        database=os.environ.get('DB_NAME', 'mushref_db'),
        charset='utf8mb4',
        collation='utf8mb4_unicode_ci'
    )

def main():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    print("=" * 50)
    print("Migration: Add UNIQUE constraint to attendance_records")
    print("=" * 50)

    # Step 1: Check for existing duplicates
    print("\n[Step 1] Checking for duplicate records...")
    cursor.execute("""
        SELECT student_id, session_id, COUNT(*) as cnt
        FROM attendance_records
        GROUP BY student_id, session_id
        HAVING cnt > 1
    """)
    duplicates = cursor.fetchall()

    if duplicates:
        print(f"  ⚠️  Found {len(duplicates)} sets of duplicate records!")
        for dup in duplicates:
            print(f"     student_id={dup['student_id']}, session_id={dup['session_id']}, count={dup['cnt']}")

        # Step 2: Clean up duplicates — keep the earliest record
        print("\n[Step 2] Cleaning up duplicates (keeping earliest record)...")
        for dup in duplicates:
            cursor.execute("""
                DELETE a FROM attendance_records a
                INNER JOIN attendance_records b
                ON a.student_id = b.student_id
                AND a.session_id = b.session_id
                AND a.id > b.id
                WHERE a.student_id = %s AND a.session_id = %s
            """, (dup['student_id'], dup['session_id']))
            print(f"     Cleaned student_id={dup['student_id']}, session_id={dup['session_id']} → removed {cursor.rowcount} duplicates")
        db.commit()
        print("  ✅ Duplicates cleaned up successfully!")
    else:
        print("  ✅ No duplicate records found.")

    # Step 3: Check if constraint already exists
    print("\n[Step 3] Checking if constraint already exists...")
    cursor.execute("""
        SELECT CONSTRAINT_NAME FROM information_schema.TABLE_CONSTRAINTS
        WHERE TABLE_SCHEMA = %s
        AND TABLE_NAME = 'attendance_records'
        AND CONSTRAINT_TYPE = 'UNIQUE'
        AND CONSTRAINT_NAME = 'unique_student_session'
    """, (os.environ.get('DB_NAME', 'mushref_db'),))
    
    existing = cursor.fetchone()
    if existing:
        print("  ✅ Constraint already exists. Nothing to do.")
    else:
        # Step 4: Add the UNIQUE constraint
        print("\n[Step 4] Adding UNIQUE constraint...")
        try:
            cursor.execute("""
                ALTER TABLE attendance_records
                ADD UNIQUE KEY unique_student_session (student_id, session_id)
            """)
            db.commit()
            print("  ✅ UNIQUE constraint added successfully!")
        except Exception as e:
            print(f"  ❌ Error adding constraint: {e}")
            db.rollback()
            sys.exit(1)

    cursor.close()
    db.close()
    print("\n" + "=" * 50)
    print("Migration completed successfully! ✅")
    print("=" * 50)


if __name__ == "__main__":
    main()

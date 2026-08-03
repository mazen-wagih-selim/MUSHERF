import mysql.connector
import os

# XAMPP Default Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'mushref_db'
}

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def create_database():
    """Connects to MySQL server to ensure the database exists before creating tables."""
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print(f"[+] Database '{DB_CONFIG['database']}' is ready.")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"[-] Error connecting to MySQL Server: {err}")
        exit(1)

def execute_schema(filename):
    """Reads the schema.sql file and executes it block by block."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        filepath = os.path.join(SCRIPT_DIR, filename)
        print(f"[+] Reading {filepath}...")
        with open(filepath, 'r', encoding='utf-8') as file:
            sql_script = file.read()

        # Split the script by semicolons to execute statements individually
        sql_commands = sql_script.split(';')

        print("[+] Executing SQL schema commands...")
        for command in sql_commands:
            try:
                if command.strip():
                    cursor.execute(command)
            except mysql.connector.Error as err:
                print(f"[-] Warning: Command failed: {err}\nCommand snippet: {command[:50]}...")

        conn.commit()
        print("\n[SUCCESS] Database schema successfully updated and synchronized!")

    except mysql.connector.Error as err:
        print(f"[-] Database Error: {err}")
    except FileNotFoundError:
        print(f"[-] Error: Could not find '{filename}'. Make sure it is in the same folder.")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    print("--- Mushref Database Migration Tool ---")
    create_database()
    execute_schema('schema.sql')
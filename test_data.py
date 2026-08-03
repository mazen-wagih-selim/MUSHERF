import mysql.connector
conn = mysql.connector.connect(host='localhost',user='root',password='',database='mushref_db')
conn.autocommit = True
c = conn.cursor()

c.execute("INSERT INTO sessions (subject_name, week_number, status, doctor_id) VALUES ('software engineering', 1, 'completed', 1)")
sid1 = c.lastrowid

c.execute("INSERT INTO sessions (subject_name, week_number, status, doctor_id) VALUES ('software engineering', 2, 'completed', 1)")
sid2 = c.lastrowid

c.execute("INSERT INTO attendance_records (student_id, session_id, status) VALUES (1, %s, 'present')", (sid1,))

print(f"Done! session1={sid1} session2={sid2}")
conn.close()
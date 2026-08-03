import mysql.connector
from config import Config

db = mysql.connector.connect(
    host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
    user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DATABASE
)
c = db.cursor()
c.execute("SET FOREIGN_KEY_CHECKS = 0")
c.execute("TRUNCATE TABLE attendance_records")
c.execute("TRUNCATE TABLE sessions")
c.execute("SET FOREIGN_KEY_CHECKS = 1")
db.commit()
print("Attendance wiped")

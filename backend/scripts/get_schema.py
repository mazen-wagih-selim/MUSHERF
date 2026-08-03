import mysql.connector
from config import Config

def get_schema():
    db = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    cursor = db.cursor()
    cursor.execute("DESCRIBE schedule")
    cols = cursor.fetchall()
    for col in cols:
        print(col)
    cursor.close()
    db.close()

if __name__ == "__main__":
    get_schema()

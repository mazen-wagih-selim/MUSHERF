import mysql.connector
from config import Config

def restore_doctors():
    db = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    cursor = db.cursor()

    doctors = [
        ("أ.د إيهاب رشدى", "ehab.roshdy@ai.znu.edu.eg", "2275"),
        ("أ.م.د. أسامة شتا", "osama.sheta@ai.znu.edu.eg", "2686"),
        ("د. أميرة فوزي", "amira.fawzy@ai.znu.edu.eg", "3955"),
        ("د. إسلام سامي", "islam.samy@ai.znu.edu.eg", "8872"),
        ("د. مروه عبداللاه", "marwa.abdellah@ai.znu.edu.eg", "4862"),
        ("د. مي عبدالستار", "mai.abdelsattar@ai.znu.edu.eg", "4063"),
        ("م. احمد يحيى", "ahmed.yahia@ai.znu.edu.eg", "2106"),
        ("م. ساره طارق", "sara.tarek@ai.znu.edu.eg", "9982"),
        ("م. شروق أسامة", "shorouk.osama@ai.znu.edu.eg", "2204"),
        ("م. عاصم مصطفى", "assem.mostafa@ai.znu.edu.eg", "4753"),
        ("م. كريم احمد", "kareem.ahmed@ai.znu.edu.eg", "2154"),
        ("م. محمود عطيه", "mahmoud.attia@ai.znu.edu.eg", "2466"),
        ("م. ندى ناجي", "nada.nagy@ai.znu.edu.eg", "3491"),
        ("م.م آلاء المر", "alaa.elmor@ai.znu.edu.eg", "1485"),
        ("م.م احمد حسام", "ahmed.hossam@ai.znu.edu.eg", "3148"),
        ("م.م ريهام مدحت", "reham.medhat@ai.znu.edu.eg", "2696"),
        ("م.م عمرو محمد", "amr.mohamed@ai.znu.edu.eg", "8404"),
        ("م.م محمد جمال", "mohamed.gamal@ai.znu.edu.eg", "4680"),
        ("م.م محمد عماد", "mohamed.emad@ai.znu.edu.eg", "5598"),
        ("م.م هناء حمزة", "hanaa.hamza@ai.znu.edu.eg", "9972"),
        ("الأدمن", "doctor@ai.znu.edu.eg", "123")
    ]

    for name, email, password in doctors:
        # Check if user exists
        cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        if user:
            # Update password
            cursor.execute("UPDATE users SET password_hash = %s, name = %s WHERE email = %s", (password, name, email))
            print(f"Updated: {email}")
        else:
            # Insert new doctor
            cursor.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, 'doctor')",
                (name, email, password)
            )
            print(f"Inserted: {email}")

    db.commit()
    cursor.close()
    db.close()
    print("Done restoring doctors!")

if __name__ == "__main__":
    restore_doctors()

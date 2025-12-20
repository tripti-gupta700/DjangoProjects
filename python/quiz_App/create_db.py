import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    answer TEXT
)
""")

questions = [
    ("Capital of India?", "Mumbai", "Delhi", "Kolkata", "Chennai", "Delhi"),
    ("5 + 3 = ?", "5", "6", "8", "9", "8"),
    ("HTML stands for?", "Hyper Text Markup Language", "High Text ML", "Home Tool ML", "None", "Hyper Text Markup Language"),
    ("Which is a programming language?", "HTML", "CSS", "Python", "HTTP", "Python"),
]

cursor.executemany("""
INSERT INTO questions (question, option1, option2, option3, option4, answer)
VALUES (?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print("Database created successfully")

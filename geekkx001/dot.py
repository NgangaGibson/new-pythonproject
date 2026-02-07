import sqlite3


conn = sqlite3.connect("mydatabasedb.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

name = input("Enter your name: ")
email = input("Enter your email: ")

cursor.execute(
    "INSERT INTO users (name, email) VALUES (?, ?)",
    (name, email)
)

conn.commit()


cursor.execute("SELECT id, name, email FROM users")
users = cursor.fetchall()
print("Users in database:")
for user in users:
    print(user)

print("✅ Data saved successfully!")

conn.close()  

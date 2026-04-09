import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY,
name TEXT,
department TEXT,
marks INTEGER
)
""")

cursor.execute("INSERT INTO students VALUES (1,'Rahul','CSE',85)")
cursor.execute("INSERT INTO students VALUES (2,'Priya','ECE',90)")
cursor.execute("INSERT INTO students VALUES (3,'Amit','CSE',78)")
cursor.execute("INSERT INTO students VALUES (4,'Neha','ME',88)")

conn.commit()
conn.close()

print("Database created successfully!")
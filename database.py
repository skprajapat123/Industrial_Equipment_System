import sqlite3

conn = sqlite3.connect("equipment.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

cursor.execute("""
INSERT INTO users(username,password)
VALUES('admin','admin123')
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS equipment(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_name TEXT,
    equipment_id TEXT,
    department TEXT,
    status TEXT
)
""")
conn.commit()
conn.close()

print("Database Created Successfully")
cursor.execute("""
CREATE TABLE IF NOT EXISTS maintenance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id TEXT,
    maintenance_date TEXT,
    technician TEXT,
    remarks TEXT
)
""")
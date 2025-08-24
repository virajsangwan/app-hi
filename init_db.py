import sqlite3

conn = sqlite3.connect('hitech.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS installations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment TEXT NOT NULL,
    location TEXT NOT NULL,
    date TEXT NOT NULL
)''')

c.execute('''CREATE TABLE IF NOT EXISTS workers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    contact TEXT NOT NULL
)''')

c.execute('''CREATE TABLE IF NOT EXISTS bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    amount REAL NOT NULL,
    date TEXT NOT NULL
)''')

conn.commit()
conn.close()

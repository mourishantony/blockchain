import sqlite3

conn = sqlite3.connect('notes.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL
)
''')

conn.commit()
conn.close()

print("✅ Database initialized successfully!")

import sqlite3

conn = sqlite3.connect('asistencia.db')
conn.execute('''CREATE TABLE IF NOT EXISTS participantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    taller1 INTEGER DEFAULT 0,
    taller2 INTEGER DEFAULT 0,
    taller3 INTEGER DEFAULT 0,
    taller4 INTEGER DEFAULT 0,
    taller5 INTEGER DEFAULT 0,
    ultima_asistencia TEXT
)''')
conn.close()
print("Base de datos inicializada correctamente.")

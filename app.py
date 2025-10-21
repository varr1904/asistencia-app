from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('asistencia.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    participantes = conn.execute('SELECT * FROM participantes').fetchall()
    conn.close()
    return render_template('index.html', participantes=participantes)

@app.route('/registrar', methods=['POST'])
def registrar():
    nombre = request.form['nombre']
    conn = get_db_connection()
    conn.execute('INSERT INTO participantes (nombre) VALUES (?)', (nombre,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'ok'})

@app.route('/asistencia', methods=['POST'])
def asistencia():
    data = request.get_json()
    participante_id = data['id']
    taller = data['taller']
    fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    conn = get_db_connection()
    conn.execute(f'UPDATE participantes SET taller{taller} = 1, ultima_asistencia = ? WHERE id = ?', (fecha, participante_id))
    conn.commit()
    conn.close()

    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

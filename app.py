from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn=sqlite3.connect('team.db')
    conn.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT, available INTEGER)')
    if conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]==0:
        conn.executemany('INSERT INTO users(name,available) VALUES(?,?)',
                         [('Alex',1),('Samantha',0),('Jordan',1)])
    conn.commit(); conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/users')
def users():
    conn=sqlite3.connect('team.db')
    data=conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return jsonify(data)

@app.route('/toggle/<int:id>')
def toggle(id):
    conn=sqlite3.connect('team.db')
    conn.execute('UPDATE users SET available=1-available WHERE id=?',(id,))
    conn.commit(); conn.close()
    return jsonify({'status':'ok'})

app.run(debug=True)

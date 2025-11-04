from flask import Flask, render_template, request, redirect
import sqlite3
import datetime
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()


def get_db_connection():
    conn = sqlite3.connect('notes.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def index():
    conn = get_db_connection()
    notes = conn.execute('SELECT * FROM notes').fetchall()
    conn.close()
    return render_template('index.html', notes=notes)


@app.route('/add', methods=['POST'])
def add_note():
    title = request.form['title']
    content = request.form['content']
    created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    conn = get_db_connection()
    conn.execute('INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)',
                 (title, content, created_at))
    conn.commit()
    conn.close()
    
    blockchain.add_block({'title': title, 'content': content, 'created_at': created_at})
    return redirect('/')


@app.route('/blockchain')
def show_chain():
    return render_template('blockchain.html', chain=blockchain.chain)


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import os


app = Flask(__name__)
DB_NAME = "tickets.db"

def init_db():
    """Initialize the SQLite database if it doesn't exist."""
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reporter_name TEXT NOT NULL,
                email TEXT NOT NULL,
                issue_type TEXT NOT NULL,
                priority TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT DEFAULT 'Open',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
        print("Database initialized.")

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    conn = get_db_connection()
    tickets = conn.execute('SELECT * FROM tickets ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('dashboard.html', tickets=tickets)

@app.route('/submit', methods=['POST'])
def submit_ticket():
    if request.method == 'POST':
        reporter_name = request.form['name']
        email = request.form['email']
        issue_type = request.form['issue_type']
        priority = request.form['priority']
        description = request.form['description']

        conn = get_db_connection()
        conn.execute('''
            INSERT INTO tickets (reporter_name, email, issue_type, priority, description)
            VALUES (?, ?, ?, ?, ?)
        ''', (reporter_name, email, issue_type, priority, description))
        conn.commit()
        conn.close()
        
        # In a real app, you might flash a message here
        return redirect(url_for('index', success=1))

@app.route('/resolve/<int:ticket_id>', methods=['POST'])
def resolve_ticket(ticket_id):
    conn = get_db_connection()
    conn.execute('UPDATE tickets SET status = ? WHERE id = ?', ('Resolved', ticket_id))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)

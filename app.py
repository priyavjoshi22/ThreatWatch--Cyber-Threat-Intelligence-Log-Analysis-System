from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ---------------- DATABASE ---------------- #

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        message TEXT,
        severity TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS threats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        threat_name TEXT,
        severity TEXT
    )
    ''')

    cursor.execute("SELECT COUNT(*) FROM threats")
    count = cursor.fetchone()[0]

    if count == 0:
        threats = [
            ('Malware', 'Critical'),
            ('Ransomware', 'Critical'),
            ('Failed Login', 'High'),
            ('Brute Force', 'High'),
            ('Port Scan', 'Medium'),
            ('Suspicious Activity', 'Low')
        ]

        cursor.executemany(
            "INSERT INTO threats(threat_name,severity) VALUES (?,?)",
            threats
        )

    conn.commit()
    conn.close()

# ---------------- THREAT ANALYSIS ---------------- #

def analyze_log(log_line):

    log = log_line.lower()

    if "malware" in log:
        return "Critical"

    elif "ransomware" in log:
        return "Critical"

    elif "failed login" in log:
        return "High"

    elif "brute force" in log:
        return "High"

    elif "port scan" in log:
        return "Medium"

    else:
        return "Low"

# ---------------- DASHBOARD ---------------- #

@app.route('/')
def dashboard():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM logs")
    total_logs = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM logs WHERE severity='Critical'")
    critical = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM logs WHERE severity='High'")
    high = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM logs WHERE severity='Medium'")
    medium = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM logs WHERE severity='Low'")
    low = cursor.fetchone()[0]

    conn.close()

    return render_template(
        'index.html',
        total_logs=total_logs,
        critical=critical,
        high=high,
        medium=medium,
        low=low
    )

# ---------------- UPLOAD ---------------- #

@app.route('/upload', methods=['GET', 'POST'])
def upload():

    if request.method == 'POST':

        file = request.files['file']

        if file:

            filepath = os.path.join(
                app.config['UPLOAD_FOLDER'],
                file.filename
            )

            file.save(filepath)

            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()

            with open(filepath, 'r', encoding='utf-8') as f:

                for line in f:

                    severity = analyze_log(line)

                    cursor.execute('''
                    INSERT INTO logs(timestamp,message,severity)
                    VALUES (?,?,?)
                    ''', (
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        line.strip(),
                        severity
                    ))

            conn.commit()
            conn.close()

            return redirect('/alerts')

    return render_template('upload.html')

# ---------------- ALERTS ---------------- #

@app.route('/alerts')
def alerts():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM logs
        ORDER BY id DESC
    """)

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        'alerts.html',
        logs=logs
    )

# ---------------- THREATS ---------------- #

@app.route('/threats')
def threats():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM threats")
    threats = cursor.fetchall()

    conn.close()

    return render_template(
        'threats.html',
        threats=threats
    )

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
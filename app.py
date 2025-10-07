from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = 'feedback.db'

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS feedback
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      name TEXT NOT NULL,
                      message TEXT NOT NULL)''')
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form['name']
        message = request.form['message']
        with sqlite3.connect(DATABASE) as conn:
            conn.execute("INSERT INTO feedback (name, message) VALUES (?, ?)", (name, message))
        return redirect(url_for('thank_you'))
    return render_template('feedback.html')

@app.route('/thank-you')
def thank_you():
    return "<h2>Thank you for your feedback!</h2><p><a href='/'>Back</a></p>"

@app.route('/api/feedback')
def api_feedback():
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, message FROM feedback")
        rows = cursor.fetchall()
    return jsonify([{'id': r[0], 'name': r[1], 'message': r[2]} for r in rows])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8082)

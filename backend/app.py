from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

notes = []
USER = {"username": "admin", "password": "1234"}

@app.route('/', methods=['GET', 'POST'])
def login():
    error = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == USER['username'] and password == USER['password']:
            return redirect(url_for('notes_page'))
        else:
            error = "Invalid credentials"
    return render_template('login.html', error=error)

@app.route('/notes', methods=['GET', 'POST'])
def notes_page():
    if request.method == 'POST':
        content = request.form['note']
        notes.append(content)
    return render_template('notes.html', notes=notes)

@app.route('/delete/<int:index>')
def delete_note(index):
    if 0 <= index < len(notes):
        notes.pop(index)
    return redirect(url_for('notes_page'))

import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))  # Use Render's port if available
    app.run(host='0.0.0.0', port=port, debug=True)
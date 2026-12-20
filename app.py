from flask import Flask, render_template, request, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3

app = Flask(__name__)
app.secret_key = "secure-secret-key"

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Blocks a page unless the user is logged in
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user' not in session:
            flash('Please login to access this page.', 'error')
            return redirect('/login')
        return f(*args, **kwargs)
    return wrapper

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        raw_password = request.form['password']

        if len(username) < 3:
            flash('Username must be at least 3 characters.', 'error')
            return render_template('register.html')

        if len(raw_password) < 6:
            flash('Password must be at least 6 characters.', 'error')
            return render_template('register.html')

        password = generate_password_hash(raw_password)

        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            db.commit()
        except sqlite3.IntegrityError:
            flash('That username is already taken.', 'error')
            return render_template('register.html')
        finally:
            db.close()

        flash('Account created! Please login.', 'success')
        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        db.close()

        if user and check_password_hash(user['password'], password):
            session['user'] = user['username']
            return redirect('/dashboard')

        flash('Invalid username or password.', 'error')

    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    db = get_db()

    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        db.execute(
            "INSERT INTO contacts (name, email) VALUES (?, ?)",
            (name, email)
        )
        db.commit()
        db.close()
        flash('Contact added.', 'success')
        return redirect('/dashboard')

    contacts = db.execute("SELECT * FROM contacts").fetchall()
    db.close()
    return render_template('dashboard.html', user=session['user'], contacts=contacts)

@app.route('/delete/<int:contact_id>', methods=['POST'])
@login_required
def delete_contact(contact_id):
    db = get_db()
    db.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    db.commit()
    db.close()
    flash('Contact deleted.', 'success')
    return redirect('/dashboard')

@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
@login_required
def edit_contact(contact_id):
    db = get_db()

    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        db.execute(
            "UPDATE contacts SET name = ?, email = ? WHERE id = ?",
            (name, email, contact_id)
        )
        db.commit()
        db.close()
        flash('Contact updated.', 'success')
        return redirect('/dashboard')

    contact = db.execute(
        "SELECT * FROM contacts WHERE id = ?", (contact_id,)
    ).fetchone()
    db.close()

    if contact is None:
        return redirect('/dashboard')
    return render_template('edit.html', contact=contact)
@app.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        current = request.form['current']
        new = request.form['new']

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (session['user'],)
        ).fetchone()

        if not check_password_hash(user['password'], current):
            flash('Current password is incorrect.', 'error')
        elif len(new) < 6:
            flash('New password must be at least 6 characters.', 'error')
        else:
            db.execute(
                "UPDATE users SET password = ? WHERE username = ?",
                (generate_password_hash(new), session['user'])
            )
            db.commit()
            db.close()
            flash('Password changed successfully.', 'success')
            return redirect('/dashboard')

        db.close()

    return render_template('change_password.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'success')
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
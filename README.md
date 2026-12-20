# User Authentication System (Register, Login, Logout) using Flask

Task 2 of the Python Full Stack Web Development internship at Maincrafts Technology.

This project extends [Task 1: User Management Web Application](https://github.com/MelindaJanice/Python-fullstack-task1) by adding registration, login, sessions and a protected dashboard.

## Features
- User registration with password hashing (Werkzeug)
- Login with session-based authentication
- Protected dashboard (only logged-in users can access it)
- Add, edit and delete contacts inside the protected dashboard
- Change password
- Secure logout
- Error messages for duplicate usernames, wrong passwords and short inputs

## Authentication Flow
1. **Register:** the user enters a username and password. Flask hashes the password with `generate_password_hash` and saves only the hash in the `users` table.
2. **Login:** Flask finds the user in the database and checks the password with `check_password_hash`.
3. **Session:** if the password is correct, Flask stores the username in `session['user']`.
4. **Protected pages:** the dashboard and the add, edit, delete and change-password routes use a `login_required` check. If there is no `user` in the session, the visitor is redirected to `/login`.
5. **Logout:** Flask removes `user` from the session and redirects to the Login page.

## Technologies Used
- Backend: Python, Flask
- Frontend: HTML, CSS
- Database: SQLite
- Security: Werkzeug password hashing
- Sessions: Flask built-in session

## Project Structure
```
python-fullstack-task2/
├── app.py
├── init_db.py
├── database.db
├── README.md
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── edit.html
│   └── change_password.html
└── static/
    └── style.css
```

## Database
- `users` (id, username UNIQUE, password hashed)
- `contacts` (id, name, email)

## How to Run
1. `pip install flask werkzeug`
2. `python init_db.py`
3. `python app.py`
4. After running `app.py`, the application can be opened in the browser at http://127.0.0.1:5000/register

## Screenshots
Registration, Login and Dashboard screenshots are submitted with the project.
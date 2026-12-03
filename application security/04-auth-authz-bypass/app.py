from flask import Flask, request, session, redirect, url_for
from functools import wraps
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

# Comptes de test
users = {
    "ayoub": {
        "password": "user123",
        "role": "USER"
    },
    "admin": {
        "password": "admin123",
        "role": "ADMIN"
    }
}


# Vérifier si l'utilisateur est connecté
def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "username" not in session:
            return "Authentication required", 401

        return function(*args, **kwargs)

    return wrapper


# Vérifier si l'utilisateur est administrateur
def admin_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        username = session.get("username")

        if not username:
            return "Authentication required", 401

        if users.get(username, {}).get("role") != "ADMIN":
            return "Access forbidden", 403

        return function(*args, **kwargs)

    return wrapper


@app.route("/")
def home():
    return """
        <h1>Authentication & Authorization Lab</h1>
        <p>POST /login to authenticate</p>
        <p>GET /vulnerable/dashboard</p>
        <p>GET /vulnerable/admin</p>
        <p>GET /secure/dashboard</p>
        <p>GET /secure/admin</p>
    """


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    user = users.get(username)

    if user and user["password"] == password:
        session["username"] = username
        return f"Welcome {username}"

    return "Invalid credentials", 401


@app.route("/logout")
def logout():
    session.clear()
    return "Logged out"


# --------------------------------
# VULNERABLE ROUTES
# --------------------------------

# Authentication Bypass
@app.route("/vulnerable/dashboard")
def vulnerable_dashboard():
    return "Welcome to the dashboard!"


# Authorization Bypass
@app.route("/vulnerable/admin")
@login_required
def vulnerable_admin():
    return "Welcome to the ADMIN dashboard!"


# --------------------------------
# SECURE ROUTES
# --------------------------------

@app.route("/secure/dashboard")
@login_required
def secure_dashboard():
    return "Welcome to the secure dashboard!"


@app.route("/secure/admin")
@admin_required
def secure_admin():
    return "Welcome to the secure ADMIN dashboard!"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

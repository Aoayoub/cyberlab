
from flask import Flask, request, session
import secrets

app = Flask(__name__)
app.secret_key = "secret"

@app.route("/login")
def login():
    session["username"] = "ayoub"
    session["csrf_token"] = secrets.token_hex(16)
    return "Logged in!"

# VULNERABLE: No CSRF verification
@app.route("/vulnerable", methods=["POST"])
def vulnerable():
    if "username" not in session:
        return "Login required", 401

    return f"Email changed to {request.form.get('email')}"

# SECURE: CSRF verification
@app.route("/secure", methods=["POST"])
def secure():
    if "username" not in session:
        return "Login required", 401

    token = request.form.get("csrf_token")

    if token != session.get("csrf_token"):
        return "Invalid CSRF token", 403

    return f"Email changed to {request.form.get('email')}"

if __name__ == "__main__":
    app.run(debug=True)

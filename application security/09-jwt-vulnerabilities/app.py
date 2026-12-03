from flask import Flask, request, jsonify
import jwt
import datetime

app = Flask(__name__)

SECRET_KEY = "secret123"

users = {
    "ayoub": {
        "password": "123456",
        "role": "USER"
    }
}

@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    user = users.get(username)

    if not user or user["password"] != password:
        return "Invalid credentials", 401

    payload = {
        "username": username,
        "role": user["role"],
        "exp": datetime.datetime.now(datetime.timezone.utc)
               + datetime.timedelta(hours=1)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return jsonify({"token": token})


@app.route("/admin", methods=["GET"])
def admin():

    token = request.headers.get("Authorization")

    if not token:
        return "Token missing", 401

    token = token.replace("Bearer ", "")

    try:
        # VULNERABILITY: signature verification disabled
        payload = jwt.decode(
            token,
            options={"verify_signature": False}
        )

        if payload.get("role") != "ADMIN":
            return "Access forbidden", 403

        return "Welcome to ADMIN dashboard!"

    except jwt.InvalidTokenError:
        return "Invalid token", 401


if __name__ == "__main__":
    app.run(debug=True)

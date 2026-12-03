
from flask import Flask, request, jsonify

app = Flask(__name__)

users = {
    1: {
        "username": "ayoub",
        "email": "ayoub@example.com",
        "role": "USER"
    }
}


# VULNERABLE
@app.route("/vulnerable/users/1", methods=["PUT"])
def vulnerable_update():

    data = request.get_json()

    # Accepts every field sent by the client
    users[1].update(data)

    return jsonify(users[1])


# SECURE
@app.route("/secure/users/1", methods=["PUT"])
def secure_update():

    data = request.get_json()

    # Only these fields can be modified
    allowed_fields = ["username", "email"]

    for field in allowed_fields:
        if field in data:
            users[1][field] = data[field]

    return jsonify(users[1])


if __name__ == "__main__":
    app.run(debug=True)

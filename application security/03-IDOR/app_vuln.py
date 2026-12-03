
from flask import Flask, jsonify

app = Flask(__name__)

users = {
    1: {
        "name": "Ayoub",
        "email": "ayoub@example.com",
        "balance": 5000
    },
    2: {
        "name": "Ahmed",
        "email": "ahmed@example.com",
        "balance": 12000
    }
}

@app.route("/account/<int:user_id>")
def get_account(user_id):

    # VULNERABLE : aucune vérification d'autorisation
    account = users.get(user_id)

    if account is None:
        return jsonify({"error": "Account not found"}), 404

    return jsonify(account)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

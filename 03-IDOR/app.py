
from flask import Flask, jsonify, request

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

# Simulation d'une authentification
@app.before_request
def authenticate():
    # En production, utiliser une véritable authentification
    request.current_user_id = 1


@app.route("/account/<int:user_id>")
def get_account(user_id):

    # Vérification de l'autorisation
    if user_id != request.current_user_id:
        return jsonify({"error": "Access denied"}), 403

    account = users.get(user_id)

    if account is None:
        return jsonify({"error": "Account not found"}), 404

    return jsonify(account)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)


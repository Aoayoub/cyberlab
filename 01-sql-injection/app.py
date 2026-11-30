from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        )

        user = cursor.fetchone()
        connection.close()

        if user:
            return "Connexion réussie !"
        else:
            return "Identifiants incorrects !"

    return """
        <form method="POST">
            <input name="username" placeholder="Username">
            <input name="password" type="password" placeholder="Password">
            <button type="submit">Login</button>
        </form>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

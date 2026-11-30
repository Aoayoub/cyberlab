from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/search")
def search():

    username = request.args.get("username", "")

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    # Vulnerable SQL query
    # union http://127.0.0.1:5001/search?username=admin'%20UNION%20SELECT%20100,'ayoub','zzzzzzz'%20--
    # recuperer les donnees a partir d error 
    # blind injection 1=1 correct  AND 1=2 fausse
    query = f"""
    SELECT id, username, password
    FROM users
    WHERE username = '{username}'
    """

    cursor.execute(query)
    results = cursor.fetchall()

    connection.close()

    return str(results)

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()

        # VULNERABLE: user input directly concatenated into SQL
        query = f"""
        SELECT * FROM users
        WHERE username = '{username}'
        AND password = '{password}'
        """

        cursor.execute(query)

        user = cursor.fetchone()
        connection.close()

        if user:
            return "Connexion réussie !"
        else:
            return "Identifiants incorrects !"

    return """
        <h2>CyberLab - Vulnerable Login</h2>
        <form method="POST">
            <input name="username" placeholder="Username">
            <input name="password" type="password" placeholder="Password">
            <button type="submit">Login</button>
        </form>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)

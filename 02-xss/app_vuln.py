from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    name = request.args.get("name", "")

    # VULNERABLE : insertion directe de l'entrée utilisateur http://127.0.0.1:5000/?name=%3Cscript%3Ealert(%22ayoub%22)%3C%2Fscript%3E
    html = f"""
    <html>
        <body>
            <h1>Bienvenue {name}</h1>
        </body>
    </html>
    """

    return html


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)



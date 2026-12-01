from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    name = request.args.get("name", "")

    html = """
    <!DOCTYPE html>
    <html>
        <body>
            <h1>Bienvenue {{ name }}</h1>
        </body>
    </html>
    """

    return render_template_string(html, name=name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)

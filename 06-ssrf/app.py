from flask import Flask, request
import requests

app = Flask(__name__)

# Internal resource
@app.route("/internal")
def internal():
    return "Secret information: Admin API key = 12345"


# VULNERABLE SSRF
@app.route("/vulnerable")
def vulnerable():
    url = request.args.get("url")

    response = requests.get(url)

    return response.text


if __name__ == "__main__":
    app.run(port=5000, debug=True)

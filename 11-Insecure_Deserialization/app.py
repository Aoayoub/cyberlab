from flask import Flask, request
import pickle
import base64

app = Flask(__name__)

@app.route("/vulnerable", methods=["POST"])
def vulnerable():
    raw_data = base64.b64decode(request.data)
    obj = pickle.loads(raw_data)

    return "Deserialization completed!"


if __name__ == "__main__":
    app.run(debug=True)

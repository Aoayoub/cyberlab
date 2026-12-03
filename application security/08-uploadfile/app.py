
from flask import Flask, request
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

os.makedirs("uploads", exist_ok=True)
os.makedirs("secure_uploads", exist_ok=True)

# VULNERABLE: accepts any file
@app.route("/vulnerable/upload", methods=["POST"])
def vulnerable_upload():

    file = request.files["file"]

    file.save("uploads/" + file.filename)

    return "File uploaded successfully!"


# SECURE: accepts only PNG and JPG
@app.route("/secure/upload", methods=["POST"])
def secure_upload():

    file = request.files["file"]

    allowed_extensions = {"jpg", "jpeg", "png"}

    if "." not in file.filename:
        return "Invalid filename", 400

    extension = file.filename.rsplit(".", 1)[1].lower()

    if extension not in allowed_extensions:
        return "File type not allowed", 400

    # Generate a safe filename
    filename = str(uuid.uuid4()) + "." + extension

    file.save(os.path.join("secure_uploads", filename))

    return "File uploaded securely!"


if __name__ == "__main__":
    app.run(debug=True)

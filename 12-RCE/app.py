
from flask import Flask, request
import subprocess

app = Flask(__name__)

# VULNERABLE : RCE
@app.route("/vulnerable", methods=["GET"])
def vulnerable():
    command = request.args.get("cmd")

    if not command:
        return "Missing cmd parameter", 400

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    return f"""
    <pre>
    STDOUT: {result.stdout}
    STDERR: {result.stderr}
    RETURN CODE: {result.returncode}
    TYPE: {type(result.stdout)}
    </pre>
"""


# SECURE : commandes autorisées uniquement
@app.route("/secure", methods=["GET"])
def secure():
    action = request.args.get("action")

    allowed_commands = {
        "identity": ["whoami"],
        "system": ["uname", "-a"]
    }

    if action not in allowed_commands:
        return "Action not allowed", 403

    result = subprocess.run(
        allowed_commands[action],
        shell=False,
        capture_output=True,
        text=True
    )

    return f"""
    <pre>
    STDOUT: {result.stdout}
    STDERR: {result.stderr}
    RETURN CODE: {result.returncode}
    TYPE: {type(result.stdout)}
    </pre>
"""


if __name__ == "__main__":
    app.run(debug=True)

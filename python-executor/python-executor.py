from flask import Flask, request
import subprocess
import uuid
import os

app = Flask(__name__)

@app.route("/execute", methods=["POST"])
def execute():
    code = request.json["code"]

    path = f"/tmp/{uuid.uuid4()}.py"

    with open(path, "w") as f:
        f.write(code)

    result = subprocess.run(
        ["python3", path],
        capture_output=True,
        text=True
    )

    os.remove(path)

    if result.returncode != 0:
        return result.stderr

    return result.stdout


app.run(host="0.0.0.0", port=5000)
from flask import Flask, request
import subprocess
import os

app = Flask(__name__)

@app.route("/execute", methods=["POST"])
def execute():
    code = request.json["code"]

    path = "/tmp/Main.java"

    with open(path, "w") as f:
        f.write(code)

    compile_result = subprocess.run(
        ["javac", path],
        capture_output=True,
        text=True
    )

    if compile_result.returncode != 0:
        return compile_result.stderr

    run_result = subprocess.run(
        ["java", "-cp", "/tmp", "Main"],
        capture_output=True,
        text=True
    )

    if run_result.returncode != 0:
        return run_result.stderr

    return run_result.stdout


app.run(host="0.0.0.0", port=5000)
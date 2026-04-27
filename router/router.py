from flask import Flask, request
import os
import requests
import base64

app = Flask(__name__)

NAME_MAP_FILE = "/tmp/name_map.txt"

SERVICES = {
    "python": "http://python-executor:5000/execute",
    "java": "http://java-executor:5000/execute",
    "dart": "http://dart-executor:5000/execute",
}


@app.route("/run", methods=["POST"])
def save_code():
    data = request.get_json()

    name = data.get("name")
    code = data.get("code", "")
    language = data.get("language")

    if not name or language not in SERVICES:
        return f"error: invalid request"

    key = f"{name}:{language}"
    encoded_code = base64.b64encode(code.encode()).decode()

    mapping = {}

 
    if os.path.exists(NAME_MAP_FILE):
        with open(NAME_MAP_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if not line or ":" not in line:
                    continue

                parts = line.split(":", 2)
                if len(parts) != 3:
                    continue

                file_name, file_lang, file_code = parts
                mapping[f"{file_name}:{file_lang}"] = file_code

  
    mapping[key] = encoded_code

    
    with open(NAME_MAP_FILE, "w") as f:
        for k, v in mapping.items():
            f.write(f"{k}:{v}\n")

    return f"Saved: {name} ({language})"


@app.route("/run", methods=["GET"])
def run_code():
    name = request.args.get("name")
    language = request.args.get("language")

    if not name or language not in SERVICES:
        return f"error: missing name or language"

    key = f"{name}:{language}"
    encoded_code = None

    if os.path.exists(NAME_MAP_FILE):
        with open(NAME_MAP_FILE, "r") as f:
            for line in f:
                line = line.strip()

                if not line or ":" not in line:
                    continue

                if line.startswith(key + ":"):
                    parts = line.split(":", 2)
                    if len(parts) == 3:
                        _, _, encoded_code = parts
                        break

    if encoded_code is None:
        return f"error: file not found: {name} ({language})"

    try:
        code = base64.b64decode(encoded_code).decode()

        res = requests.post(
            SERVICES[language],
            json={"code": code}
        )

        output = res.text

    except Exception as e:
        return f"error: execution failed: {str(e)}"

    return {
        "name": name,
        "language": language,
        "code": code,
        "output": output
    }



@app.route("/files", methods=["GET"])
def list_files():
    if not os.path.exists(NAME_MAP_FILE):
        return "No files saved"

    result = []

    with open(NAME_MAP_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue

            parts = line.split(":", 2)
            if len(parts) != 3:
                continue

            name, lang, _ = parts
            result.append(f"{name} ({lang})")

    return "\n".join(result)


app.run(host="0.0.0.0", port=5000)
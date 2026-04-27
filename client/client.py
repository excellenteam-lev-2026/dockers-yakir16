from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

ROUTER_URL = "http://router:5000"

HTML = """
<h2>Code Runner</h2>

<form method="post">

    File name:<br>
    <input name="filename" value="{{ filename }}">

    <br><br>

    Language:
    <select name="language">
        <option value="python">Python</option>
        <option value="java">Java</option>
        <option value="dart">Dart</option>
    </select>

    <br><br>

    Code:<br>
    <textarea name="code" style="width:100%;height:200px;">{{ code }}</textarea><br><br>

    <button name="action" value="save" type="submit" title="write the file name and choose appropriate language">Save</button>
    <button name="action" value="run" type="submit" title="write the file name and choose appropriate language">Run</button>
    <button name="action" value="list" type="submit" title="list of all existing files and their language">List Files</button>

</form>

<hr>

<pre>{{ result }}</pre>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    code = ""
    filename = ""

    if request.method == "POST":
        action = request.form["action"]
        filename = request.form.get("filename", "")
        language = request.form.get("language", "python")
        code = request.form.get("code", "")

      
        if action == "save":
            try:
                res = requests.post(
                    f"{ROUTER_URL}/run",
                    json={
                        "name": filename,
                        "code": code,
                        "language": language
                    }
                )
                result = res.text
            except Exception as e:
                result = f"Error: {str(e)}"

       
        elif action == "run":
            try:
                res = requests.get(
                    f"{ROUTER_URL}/run",
                    params={
                        "name": filename,
                        "language": language
                    }
                )

                data = res.json()

                if "error" in data:
                    result = data["error"]
                else:
                    result = data["output"]
                    code = data["code"]

            except Exception as e:
                result = f"Error: {str(e)}"

      
        elif action == "list":
            try:
                res = requests.get(f"{ROUTER_URL}/files")
                result = res.text
            except Exception as e:
                result = f"Error: {str(e)}"

    return render_template_string(
        HTML,
        result=result,
        code=code,
        filename=filename
    )

app.run(host="0.0.0.0", port=5004)
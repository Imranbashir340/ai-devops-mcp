from flask import Flask
import os

app = Flask(__name__)

@app.route("/logs")
def logs():
    with open("../logs/app.log") as f:
        return f.read()

@app.route("/trigger-deploy", methods=["POST"])
def deploy():
    os.system("echo Deploy triggered")
    return {"status": "ok"}

app.run(host="0.0.0.0", port=5000)

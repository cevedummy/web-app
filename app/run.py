import hashlib
import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run() -> str:
    command = request.args.get("cmd", "")
    return subprocess.check_output(command, shell=True).decode()


@app.route("/hash")
def weak_hash() -> str:
    return hashlib.md5(request.args.get("value", "").encode()).hexdigest()

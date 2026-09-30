"""A different project, in a different repo, with one real flaw."""
import subprocess
from flask import Flask, request
app = Flask(__name__)

@app.route("/")
def home():
    return {"status": "ok", "service": "target-test"}

@app.route("/convert")
def convert():
    # Deliberately bad: the parameter reaches a shell. Bandit should catch it.
    target = request.args.get("file", "README.md")
    return {"out": subprocess.check_output("wc -l " + target, shell=True, text=True)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

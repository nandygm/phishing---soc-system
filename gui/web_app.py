from flask import Flask, render_template, request
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app import soc_pipeline

app = Flask(__name__, template_folder="../templates")

@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    if request.method == "POST":
        email_text = request.form["email"]
        report = soc_pipeline(email_text)
    return render_template("index.html", report=report)

if __name__ == "__main__":
    app.run(debug=True)

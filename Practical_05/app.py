import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", username="Alice", items=["A", "B", "C"])

if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5005)), debug=True)

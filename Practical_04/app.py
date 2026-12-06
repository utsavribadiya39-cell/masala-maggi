import os
from flask import Flask

app = Flask(__name__)

@app.route("/user/<name>")
def greet_user(name):
    return f"Hello, {name}!"

@app.route("/square/<int:num>")
def square(num):
    return f"The square of {num} is {num * num}"

if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5004)), debug=True)

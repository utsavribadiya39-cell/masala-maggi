from flask import Flask, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///crud.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    users = User.query.all()
    return render_template("index.html", users=users)

@app.route("/add")
def add_user():
    # Create (Insert); avoid adding duplicate data on repeated visits
    if not User.query.filter_by(username="john").first():
        db.session.add(User(username="john", email="john@mail.com"))
        db.session.commit()
    return "Record inserted. Visit / to view users. <a href='/'>Home</a>"

@app.route("/update/<int:id>")
def update_user(id):
    user = User.query.get_or_404(id)
    user.email = "newjohn@mail.com"
    db.session.commit()
    return "Record updated. <a href='/'>Home</a>"

@app.route("/delete/<int:id>")
def delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return "Record deleted. <a href='/'>Home</a>"

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///secure.db"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(200))

def login(username, password):
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password, password):
        return "Login successful"
    return "Invalid credentials"

with app.app_context():
    db.drop_all()
    db.create_all()
    hashed_pw = generate_password_hash("mypassword")
    db.session.add(User(username="john", password=hashed_pw))
    db.session.commit()

    print("Password stored in database:")
    print(User.query.filter_by(username="john").first().password)
    print("\nSame password hashed again (new salt):")
    print(generate_password_hash("mypassword"))
    print("\nlogin('john', 'mypassword') ->", login("john", "mypassword"))
    print("login('john', 'wrongpassword') ->", login("john", "wrongpassword"))

if __name__ == "__main__":
    app.run(debug=True)

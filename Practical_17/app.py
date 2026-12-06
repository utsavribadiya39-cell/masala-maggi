from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///api.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

@app.route("/")
def home():
    return "User REST API"

@app.route("/api/users", methods=["GET", "POST"])
def users_api():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        if not data.get("username") or not data.get("email"):
            return jsonify({"message": "username and email are required"}), 400
        if User.query.filter((User.username == data["username"]) |
                             (User.email == data["email"])).first():
            return jsonify({"message": "user already exists"}), 409
        user = User(username=data["username"], email=data["email"])
        db.session.add(user)
        db.session.commit()
        return jsonify({"id": user.id, "username": user.username}), 201
    users = User.query.all()
    return jsonify([{"id": u.id, "username": u.username} for u in users])

@app.route("/api/users/<int:user_id>", methods=["GET", "PUT", "DELETE"])
def user_detail_api(user_id):
    user = db.get_or_404(User, user_id)
    if request.method == "PUT":
        data = request.get_json(silent=True) or {}
        user.username = data.get("username", user.username)
        user.email = data.get("email", user.email)
        db.session.commit()
        return jsonify({"message": "updated"})
    if request.method == "DELETE":
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "deleted"})
    return jsonify({"id": user.id, "username": user.username, "email": user.email})

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)

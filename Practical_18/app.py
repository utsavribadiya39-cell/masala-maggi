from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///token.db"
app.config["JWT_SECRET_KEY"] = "replace-this-with-a-long-random-secret"
db = SQLAlchemy(app)
jwt = JWTManager(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(200))

@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json(silent=True) or {}
    user = User.query.filter_by(username=data.get("username")).first()
    if user and check_password_hash(user.password, data.get("password", "")):
        token = create_access_token(identity=str(user.id))
        return jsonify(access_token=token)
    return jsonify({"message": "Invalid credentials"}), 401

@app.route("/api/protected")
@jwt_required()
def protected():
    return jsonify(logged_in_as=get_jwt_identity())

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username="john").first():
        db.session.add(User(username="john", password=generate_password_hash("mypassword")))
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)

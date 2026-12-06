import os
import tempfile
import unittest

from app import app, db

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp(suffix=".db")
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + self.db_path
        app.config["TESTING"] = True
        self.client = app.test_client()
        with app.app_context():
            db.drop_all()
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_api_users_get(self):
        response = self.client.get("/api/users")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, "application/json")

    def test_api_users_post(self):
        user = {"username": "john", "email": "john@mail.com"}
        response = self.client.post("/api/users", json=user)
        self.assertEqual(response.status_code, 201)

if __name__ == "__main__":
    unittest.main()

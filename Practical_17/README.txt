Run:
    py app.py
API base URL: http://127.0.0.1:5000

Use Postman (Body > raw > JSON) or curl:
POST /api/users
{"username":"john","email":"john@mail.com"}

GET /api/users
PUT /api/users/1
{"username":"johnny"}

DELETE /api/users/1

The app returns JSON and HTTP status codes.

Run:
    py app.py
Demo user: john
Demo password: mypassword

1. POST http://127.0.0.1:5000/api/login with JSON:
   {"username":"john","password":"mypassword"}
2. Copy access_token from response.
3. GET http://127.0.0.1:5000/api/protected with header:
   Authorization: Bearer YOUR_ACCESS_TOKEN
The protected route returns 401 if the token is missing or invalid.

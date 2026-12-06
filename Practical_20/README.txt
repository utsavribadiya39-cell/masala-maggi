LOCAL RUN:
    py -m pip install -r requirements.txt
    py app.py

DEPLOYMENT PREPARATION:
- requirements.txt lists Flask and Gunicorn.
- Procfile contains: web: gunicorn app:app
- Initialize Git and commit:
      git init
      git add .
      git commit -m "Initial deployment"

This prepares deployment files only. It does not deploy the application to a hosting provider.

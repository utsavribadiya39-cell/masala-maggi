Run these commands from the Practical_12 folder, in order:

    py -m flask --app app db init
    py -m flask --app app db migrate -m "initial migration"
    py -m flask --app app db upgrade

The email column is included in app.py to demonstrate a schema change. To demonstrate two separate migrations as in the journal:
1. Temporarily remove the email column from the User model before the first migration and upgrade.
2. Add the email column back.
3. Run:
       py -m flask --app app db migrate -m "add email column"
       py -m flask --app app db upgrade
4. View migration history:
       py -m flask --app app db history

If you already initialized migrations, do not run db init again. The SQLite database and migrations folder are created locally.

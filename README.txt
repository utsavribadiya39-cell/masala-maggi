FLASK PRACTICALS 11 TO 20 - READY TO RUN
========================================

SETUP (run once)
1. Extract this ZIP file.
2. Open the extracted Flask_Practicals_P11_P20 folder in VS Code.
3. Open Terminal > New Terminal.
4. Create and activate a virtual environment:
      py -m venv .venv
      .\.venv\Scripts\Activate.ps1
   If PowerShell blocks activation, run:
      Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   Then activate again.
5. Install all packages:
      py -m pip install --upgrade pip
      py -m pip install -r requirements.txt

RUN EACH PRACTICAL
- Change into that practical's folder, e.g.:
      cd Practical_11
- Run the command shown in that practical's README.txt.
- For web apps, open the local URL printed or listed in the README.
- Stop a running server with Ctrl+C.
- Run only one practical server at a time.

NOTES
- Practical 12 uses Flask-Migrate commands.
- Practicals 13-16 use login/forms/database features.
- Practical 17 is a JSON REST API; test it using Postman or curl.
- Practical 18 is a JWT API; use Postman or curl.
- Practical 19 runs unit tests.
- Practical 20 prepares a deployment configuration; it does not publish the app online.

PRACTICAL 1: VIRTUAL ENVIRONMENT AND FLASK INSTALLATION

Open a terminal in the main project folder and run:
    py -m venv .venv
    .\.venv\Scripts\Activate.ps1
    py -m pip install --upgrade pip
    py -m pip install -r requirements.txt

Check:
    py --version
    py -m pip --version
    py -m pip show flask

If PowerShell blocks activation:
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Then activate again:
    .\.venv\Scripts\Activate.ps1

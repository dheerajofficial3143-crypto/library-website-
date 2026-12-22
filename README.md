# Pawan Dakad Library — 3D Scroll Website

A responsive library landing website built with **Python Flask + HTML + CSS + JavaScript**.
Python runs the local web server and handles the demo enquiry form. The 3D scroll/reveal,
book illustration, pointer tilt and scroll progress effects run in the browser.

## 1. Open in VS Code
1. Extract `Pawan_Dakad_Library_3D_Website.zip`.
2. Open VS Code → **File → Open Folder** → select `Pawan_Dakad_Library_3D_Website`.
3. Open **Terminal → New Terminal**.

## 2. Install Python
Install Python 3.11 or newer from https://www.python.org/downloads/ .
During installation on Windows, tick **Add Python to PATH**. Close and reopen VS Code after installing.

Check:
```powershell
py --version
```

## 3. Create and activate a virtual environment (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, use this temporary setting in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
If you prefer not to activate it, run the venv Python directly:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## 4. Install and run
```powershell
python -m pip install -r requirements.txt
python app.py
```
Open the local address shown in the terminal, normally **http://127.0.0.1:5000**.
Press `Ctrl + C` in the terminal to stop the server.

## 5. Customize
- Edit text and sections in `templates/index.html`.
- Change colors, spacing and responsive layouts in `static/css/style.css`.
- Change scroll and pointer effects in `static/js/main.js`.
- Change the demo enquiry handling in `app.py`.

## Notes before publishing
- Membership fees and hours are seeded from the supplied project details. Confirm they are still correct with the library owner.
- The contact form is a demo: it prints enquiries to the terminal and does not save or email them. Add a database/email service before collecting real enquiries.
- Change `app.secret_key`, turn off Flask debug mode, and deploy behind a production WSGI server before public hosting.
- Google Fonts are loaded from Google, so those fonts need internet access. The rest of the styling and animations are local.

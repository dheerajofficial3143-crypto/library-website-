# Cinematic 3D upgrade

Includes a real-time Three.js WebGL scene with 3D bookshelves, book spines, a floating open book, warm lighting and dust particles. Scroll position drives the camera; pointer movement adjusts the view.

## Run in VS Code (Windows)
1. Extract the ZIP and open the project folder in VS Code.
2. Open Terminal → New Terminal.
3. If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then `\.venv\Scripts\Activate.ps1`.
4. Run `python -m pip install -r requirements.txt` and `python app.py`.
5. Open `http://127.0.0.1:5000`.

Three.js is loaded from jsDelivr, so the browser needs internet access and WebGL enabled. The enquiry form remains a demo that prints messages in the terminal only.

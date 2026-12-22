from flask import Flask, render_template, request, flash, redirect, url_for
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill in all fields.", "error")
    else:
        # Demo behavior: show a confirmation. Connect a database/email service
        # before using this form to collect real enquiries.
        print(f"[{datetime.now().isoformat(timespec='seconds')}] Enquiry from {name} <{email}>: {message}")
        flash("Thank you! Your enquiry has been received in this demo.", "success")

    return redirect(url_for("home") + "#contact")

if __name__ == "__main__":
    app.run(debug=True)

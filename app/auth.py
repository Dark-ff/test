from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)

# Mutable credential store
USER_CREDENTIALS = {
    "admin": generate_password_hash("password123")
}


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in USER_CREDENTIALS and check_password_hash(USER_CREDENTIALS[username], password):
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@auth_bp.route("/change-password", methods=["GET", "POST"])
def change_password():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        current = request.form.get("current_password")
        new = request.form.get("new_password")

        username = session["user"]

        if check_password_hash(USER_CREDENTIALS[username], current):
            USER_CREDENTIALS[username] = generate_password_hash(new)
            return render_template("change_password.html", success="Password changed successfully")
        else:
            return render_template("change_password.html", error="Current password incorrect")

    return render_template("change_password.html")


@auth_bp.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("auth.login"))
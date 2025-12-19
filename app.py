from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps

app = Flask(__name__)
app.secret_key = "rahasia-login"


# ====================
# Middleware Login
# ====================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


# ====================
# Routing Pages (Public)
# ====================
@app.route("/")
def home():
    return render_template("pages/home.html")


@app.route("/about")
def about():
    return render_template("pages/about.html")


@app.route("/gallery")
def gallery():
    return render_template("pages/gallery.html")


@app.route("/contact")
def contact():
    return render_template("pages/contact.html")


# ====================
# Login & Logout
# ====================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # LOGIN SEDERHANA (hardcode)
        if username == "admin" and password == "12345":
            session["logged_in"] = True
            session["username"] = username
            return redirect(url_for("dashboard"))
        else:
            return render_template(
                "pages/login.html",
                error="Username atau password salah"
            )

    return render_template("pages/login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


# ====================
# Dashboard (Protected)
# ====================
@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("pages/dashboard.html")


# ====================
# App Runner
# ====================
if __name__ == "__main__":
    app.run(debug=True)

from flask import Blueprint, render_template

web_bp = Blueprint("web_bp", __name__)

@web_bp.route("/")
def home():
    return render_template("login.html")

@web_bp.route("/login")
def login_page():
    return render_template("login.html")

@web_bp.route("/register")
def register_page():
    return render_template("register.html")

@web_bp.route("/admin-login")
def admin_login_page():
    return render_template("admin_login.html")

@web_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@web_bp.route("/admin-dashboard")
def admin_dashboard():
    return render_template("admin_dashboard.html")
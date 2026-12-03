from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_babel import _
from flask_login import current_user, login_required, login_user, logout_user

from core.extensions import db

from .models import User

bp = Blueprint(
    "accounts", __name__, url_prefix="/accounts", template_folder="templates"
)


def _safe_next(target):
    """Only follow relative redirects (prevents open-redirect attacks)."""
    if (
        target
        and target.startswith("/")
        and not target.startswith("//")
        and "\\" not in target
    ):
        return target
    return "/"


def _find_user(email):
    return db.session.execute(
        db.select(User).filter_by(email=email)
    ).scalar_one_or_none()


@bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if _find_user(email):
            flash(_("Email is already registered."), "danger")
            return render_template("accounts/register.html")
        user = User(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        flash(_("Welcome! Your account has been created."), "success")
        return redirect(_safe_next(request.args.get("next")))
    return render_template("accounts/register.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        user = _find_user(email)
        if user and user.check_password(request.form.get("password", "")):
            login_user(user)
            flash(_("Welcome back!"), "success")
            return redirect(_safe_next(request.args.get("next")))
        flash(_("Invalid email or password."), "danger")
    return render_template("accounts/login.html")


@bp.post("/logout")
@login_required
def logout():
    logout_user()
    flash(_("You have been logged out."), "success")
    return redirect(url_for("accounts.login"))


@bp.get("/profile")
@login_required
def profile():
    return render_template("accounts/profile.html")

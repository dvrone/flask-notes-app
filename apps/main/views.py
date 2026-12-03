from flask import (Blueprint, current_app, jsonify, redirect, render_template,
                   request, session, url_for)

SUPPORTED_LANGUAGES = {"en", "uz", "ru"}
bp = Blueprint("main", __name__, template_folder="templates")


@bp.get("/")
def index():
    return render_template("main/index.html", apps=current_app.config["INSTALLED_APPS"])


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.post("/set-language")
def set_language():
    lang = request.form.get("lang", "").strip().lower()
    if lang in SUPPORTED_LANGUAGES:
        session["lang"] = lang
        session.permanent = True

    next_url = request.form.get("next") or request.referrer or url_for("main.index")
    if not next_url.startswith("/") or next_url.startswith("//") or "\\" in next_url:
        next_url = url_for("main.index")

    return redirect(next_url)

from flask import Blueprint, current_app, jsonify, render_template

bp = Blueprint("main", __name__, template_folder="templates")


@bp.get("/")
def index():
    return render_template("main/index.html", apps=current_app.config["INSTALLED_APPS"])


@bp.get("/health")
def health():
    return jsonify(status="ok")

"""Error handlers: JSON for API clients, HTML for browsers."""

from flask import jsonify, render_template, request
from werkzeug.exceptions import HTTPException


def register_error_handlers(app):
    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        wants_json = (
            request.path.startswith("/api")
            or request.accept_mimetypes.best == "application/json"
        )
        if wants_json:
            return jsonify(error=error.name, message=error.description), error.code
        return render_template("errors/error.html", error=error), error.code

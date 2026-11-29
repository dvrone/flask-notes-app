"""Application factory."""

import importlib
import importlib.util

from flask import Flask

from config import get_config

from . import extensions
from .errors import register_error_handlers


def create_app(config_name=None):
    config = get_config(config_name)
    app = Flask(__name__, root_path=str(config.BASE_DIR), instance_relative_config=True)
    app.config.from_object(config)

    extensions.init_extensions(app)
    register_apps(app)
    register_error_handlers(app)
    return app


def _has(module: str) -> bool:
    return importlib.util.find_spec(module) is not None


def register_apps(app):
    """Load every entry of INSTALLED_APPS.

    Per app (all optional except that something must expose a blueprint):
      models.py    imported so the ORM / migrations see the models
      events.py    imported (e.g. Flask-SocketIO handlers)
      admin.py     imported (Flask-Admin model views, like Django's admin.py)
      views.py     must define `bp` (or a `blueprints` list)
      commands.py  `commands = [click commands]` added to the CLI
    """
    csrf = getattr(extensions, "csrf", None)
    for dotted in app.config["INSTALLED_APPS"]:
        for sub in ("models", "events", "admin"):
            if _has(f"{dotted}.{sub}"):
                importlib.import_module(f"{dotted}.{sub}")

        if _has(f"{dotted}.views"):
            views = importlib.import_module(f"{dotted}.views")
            for bp in getattr(views, "blueprints", None) or [views.bp]:
                app.register_blueprint(bp)
                # Token-authenticated JSON APIs don't use CSRF cookies.
                if csrf is not None and (bp.url_prefix or "").startswith("/api"):
                    csrf.exempt(bp)

        if _has(f"{dotted}.commands"):
            for command in importlib.import_module(f"{dotted}.commands").commands:
                app.cli.add_command(command)

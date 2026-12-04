"""Flask extension instances.

They live here (not inside create_app) so any module can do
`from core.extensions import db` without circular imports.

`python manage.py add <extension>` inserts code at the `# forge:` markers below -
please keep those comments.
"""

from flask import current_app, request, session
from flask_admin import Admin
from flask_babel import Babel
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

from .admin_views import SecureAdminIndexView

# forge:imports


db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
csrf = CSRFProtect()
admin = Admin(
    name="Flask Notes",
    index_view=SecureAdminIndexView(),
)
babel = Babel()
# forge:instances


def get_locale():
    supported = current_app.config.get(
        "BABEL_SUPPORTED_LOCALES",
        ["en", "uz", "ru"],
    )
    default = current_app.config.get("BABEL_DEFAULT_LOCALE", "en")

    lang = session.get("lang")
    if lang in supported:
        return lang

    return request.accept_languages.best_match(supported) or default


def init_extensions(app):
    """Bind every extension to the application (called by create_app)."""
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "accounts.login"
    login_manager.login_message_category = "warning"
    csrf.init_app(app)
    admin.init_app(app)
    babel.init_app(app, locale_selector=get_locale)
    app.jinja_env.globals["get_locale"] = get_locale
    # forge:init

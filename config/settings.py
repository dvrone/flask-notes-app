"""Project settings (Django-style). Secrets and per-environment values come from .env."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

INSECURE_KEY = "insecure-dev-key-change-me"


class BaseConfig:
    BASE_DIR = BASE_DIR
    SECRET_KEY = os.getenv("SECRET_KEY", INSECURE_KEY)
    DEBUG = False
    TESTING = False

    # Blueprint packages under apps/. `manage.py startapp <name>` appends here.
    INSTALLED_APPS = [
        "apps.main",
        "apps.accounts",
        "apps.notes",
        # forge:apps
    ]

    # Flask-SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask-Babel
    BABEL_DEFAULT_LOCALE = os.getenv("BABEL_DEFAULT_LOCALE", "en")
    BABEL_SUPPORTED_LOCALES = ["en", "uz", "ru"]
    BABEL_TRANSLATION_DIRECTORIES = str(BASE_DIR / "translations")
    BABEL_DEFAULT_TIMEZONE = "UTC"

    # forge:settings


class DevelopmentConfig(BaseConfig):
    DEBUG = True


class TestingConfig(BaseConfig):
    TESTING = True
    SECRET_KEY = "testing-secret-key"
    WTF_CSRF_ENABLED = False
    RATELIMIT_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite://"


class ProductionConfig(BaseConfig):
    DEBUG = False
    # forge:prod-settings


CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(name=None):
    name = name or os.getenv("APP_ENV", "development")
    try:
        config = CONFIGS[name]
    except KeyError:
        raise RuntimeError(
            f"Unknown APP_ENV '{name}'. Choose one of: {', '.join(CONFIGS)}"
        ) from None
    if name == "production" and config.SECRET_KEY == INSECURE_KEY:
        raise RuntimeError("SECRET_KEY must be set in the environment for production.")
    return config

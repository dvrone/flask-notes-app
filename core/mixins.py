"""Reusable model mixins."""

from datetime import datetime, timezone

from .extensions import db


def _now():
    return datetime.now(timezone.utc)


class TimestampMixin:
    """Adds created_at / updated_at columns:  class Post(TimestampMixin, db.Model)"""

    created_at = db.Column(db.DateTime, default=_now, nullable=False)
    updated_at = db.Column(db.DateTime, default=_now, onupdate=_now, nullable=False)

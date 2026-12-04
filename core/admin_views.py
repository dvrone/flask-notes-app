"""Access-controlled Flask-Admin views and dashboard."""

from flask import abort, redirect, request, url_for
from flask_admin import AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user


class AdminAccessMixin:
    def is_accessible(self):
        return current_user.is_authenticated and bool(
            getattr(current_user, "is_admin", False)
        )

    def inaccessible_callback(self, name, **kwargs):
        if current_user.is_authenticated:
            abort(403)

        return redirect(url_for("accounts.login", next=request.path))


class SecureAdminIndexView(AdminAccessMixin, AdminIndexView):

    @expose("/")
    def index(self):
        from sqlalchemy import func

        from apps.accounts.models import User
        from apps.notes.models import Note
        from core.extensions import db

        stats = {
            "total_users": db.session.scalar(db.select(func.count(User.id))) or 0,
            "total_notes": db.session.scalar(db.select(func.count(Note.id))) or 0,
            "admin_users": db.session.scalar(
                db.select(func.count(User.id)).where(User.is_admin.is_(True))
            )
            or 0,
        }

        stats["regular_users"] = stats["total_users"] - stats["admin_users"]

        recent_users = db.session.scalars(
            db.select(User).order_by(User.created_at.desc()).limit(5)
        ).all()

        recent_notes = db.session.scalars(
            db.select(Note).order_by(Note.created_at.desc()).limit(5)
        ).all()

        return self.render(
            "admin/index.html",
            stats=stats,
            recent_users=recent_users,
            recent_notes=recent_notes,
        )


class SecureModelView(AdminAccessMixin, ModelView):
    pass

"""Access-controlled Flask-Admin views.

Only authenticated users with `is_admin = True` may open the admin panel:
  * anonymous visitors are redirected to the login page,
  * signed-in non-admins get 403.

Always use these classes instead of the bare Flask-Admin ones:
    admin.add_view(SecureModelView(Model, db))
"""

from flask import abort, redirect, request, url_for
from flask_admin import AdminIndexView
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
    pass


class SecureModelView(AdminAccessMixin, ModelView):
    pass

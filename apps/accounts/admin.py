from core.admin_views import SecureModelView
from core.extensions import admin, db

from .models import User


class UserAdmin(SecureModelView):
    column_list = ["id", "email", "is_admin", "created_at"]
    column_searchable_list = ["email"]
    form_columns = ["email", "is_admin"]
    can_create = (
        False  # passwords are set via /accounts/register or `manage.py createsuperuser`
    )


admin.add_view(UserAdmin(User, db, name="Users", endpoint="admin_users", url="users"))

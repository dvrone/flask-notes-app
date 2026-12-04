"""Flask-Admin configuration for user management."""

from core.admin_views import SecureModelView
from core.extensions import admin, db

from .models import User


class UserAdmin(SecureModelView):
    column_list = [
        "id",
        "email",
        "is_admin",
        "notes",
        "created_at",
        "updated_at",
    ]

    column_searchable_list = [
        "email",
    ]

    column_filters = [
        "is_admin",
        "created_at",
        "updated_at",
    ]

    column_default_sort = ("created_at", True)

    column_labels = {
        "id": "ID",
        "email": "Email",
        "is_admin": "Administrator",
        "notes": "Notes",
        "created_at": "Registered at",
        "updated_at": "Updated at",
    }

    form_columns = [
        "email",
        "is_admin",
    ]

    page_size = 20

    can_create = False
    can_edit = True
    can_delete = True
    can_view_details = True


admin.add_view(
    UserAdmin(
        User,
        db,
        name="Users",
        endpoint="admin_users",
        url="users",
    )
)

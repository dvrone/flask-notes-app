"""Flask-Admin configuration for notes management."""

from core.admin_views import SecureModelView
from core.extensions import admin, db

from .models import Note


class NoteAdmin(SecureModelView):
    column_list = [
        "id",
        "title",
        "user",
        "created_at",
        "updated_at",
    ]

    column_searchable_list = [
        "title",
        "description",
        "content",
    ]

    column_filters = [
        "created_at",
        "updated_at",
    ]

    column_default_sort = ("created_at", True)

    column_labels = {
        "id": "ID",
        "title": "Title",
        "user": "Author",
        "created_at": "Created at",
        "updated_at": "Updated at",
    }

    column_exclude_list = ["content"]

    page_size = 20

    can_create = True
    can_edit = True
    can_delete = True
    can_view_details = True


admin.add_view(
    NoteAdmin(
        Note,
        db,
        name="Notes",
        endpoint="admin_notes",
        url="notes",
    )
)

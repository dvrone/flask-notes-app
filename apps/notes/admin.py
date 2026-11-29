from core.admin_views import SecureModelView
from core.extensions import admin, db

from .models import Note

# The `admin_` endpoint prefix avoids blueprint naming conflicts.
admin.add_view(
    SecureModelView(
        Note,
        db,
        name="Notes",
        endpoint="admin_notes",
        url="notes",
    )
)

from core.extensions import db
from core.mixins import TimestampMixin


class Note(TimestampMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    content = db.Column(db.Text, nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
    )

    user = db.relationship("User", backref="notes")

    def __repr__(self):
        return f"<Note {self.id} {self.title!r}>"

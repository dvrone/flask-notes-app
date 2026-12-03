from flask_babel import lazy_gettext as _l
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField
from wtforms.validators import DataRequired, Length


class NoteForm(FlaskForm):
    title = StringField(
        _l("Title"),
        validators=[DataRequired()],
    )
    description = StringField(
        _l("Description"),
        validators=[Length(max=255)],
    )
    content = TextAreaField(
        _l("Content"),
        validators=[DataRequired()],
    )

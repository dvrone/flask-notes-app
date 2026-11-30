from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from core.extensions import db

from .forms import NoteForm
from .models import Note

bp = Blueprint("notes", __name__, url_prefix="/notes", template_folder="templates")


@bp.get("/")
@login_required
def index():
    notes = (
        Note.query.filter_by(user_id=current_user.id)
        .order_by(Note.created_at.desc())
        .all()
    )

    return render_template("notes/index.html", notes=notes)


@bp.get("/<int:note_id>")
@login_required
def detail(note_id):
    note = Note.query.filter_by(
        id=note_id,
        user_id=current_user.id,
    ).first_or_404()

    return render_template("notes/detail.html", note=note)


@bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    form = NoteForm()

    if form.validate_on_submit():
        note = Note(
            title=form.title.data,
            content=form.content.data,
            user_id=current_user.id,
        )

        db.session.add(note)
        db.session.commit()

        flash("Note created successfully.", "success")
        return redirect(url_for("notes.index"))

    return render_template("notes/form.html", form=form, title="Create Note")


@bp.route("/<int:note_id>/edit", methods=["GET", "POST"])
@login_required
def edit(note_id):
    note = Note.query.filter_by(
        id=note_id,
        user_id=current_user.id,
    ).first_or_404()

    form = NoteForm(obj=note)

    if form.validate_on_submit():
        form.populate_obj(note)
        db.session.commit()

        flash("Note updated successfully.", "success")
        return redirect(url_for("notes.index"))

    return render_template("notes/form.html", form=form, title="Edit Note")


@bp.post("/<int:note_id>/delete")
@login_required
def delete(note_id):
    note = Note.query.filter_by(
        id=note_id,
        user_id=current_user.id,
    ).first_or_404()

    db.session.delete(note)
    db.session.commit()

    flash("Note deleted successfully.", "success")
    return redirect(url_for("notes.index"))

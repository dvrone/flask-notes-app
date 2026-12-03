from flask import (Blueprint, flash, jsonify, redirect, render_template,
                   request, url_for)
from flask_babel import _
from flask_login import current_user, login_required

from core.extensions import db

from .forms import NoteForm
from .models import Note
from .services.markdown import render_markdown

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

    rendered_content = render_markdown(note.content)

    return render_template(
        "notes/detail.html",
        note=note,
        rendered_content=rendered_content,
    )


@bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    form = NoteForm()

    if form.validate_on_submit():
        note = Note(
            title=form.title.data,
            description=form.description.data,
            content=form.content.data,
            user_id=current_user.id,
        )

        db.session.add(note)
        db.session.commit()

        flash(_("Note created successfully."), "success")
        return redirect(url_for("notes.index"))

    return render_template("notes/form.html", form=form, title=_("Create Note"))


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

        flash(_("Note updated successfully."), "success")
        return redirect(url_for("notes.index"))

    return render_template("notes/form.html", form=form, title=_("Edit Note"))


@bp.post("/<int:note_id>/delete")
@login_required
def delete(note_id):
    note = Note.query.filter_by(
        id=note_id,
        user_id=current_user.id,
    ).first_or_404()

    db.session.delete(note)
    db.session.commit()

    flash(_("Note deleted successfully."), "success")
    return redirect(url_for("notes.index"))


@bp.post("/preview")
@login_required
def preview():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "")

    if not isinstance(content, str):
        return jsonify({"error": _("Invalid content")}), 400

    if len(content) > 100_000:
        return jsonify({"error": _("Content is too long")}), 413

    html = render_markdown(content)

    return jsonify({"html": html})

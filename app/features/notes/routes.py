from flask import flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app.features.notes import notes_bp, services
from app.features.notes.forms import NoteForm


@notes_bp.route("/", methods=["GET", "POST"] )
@login_required
def index():
    form = NoteForm()
    if form.validate_on_submit():
        services.create_note(current_user, form.text.data)
        flash("Nota guardada.", "success")
        return redirect(url_for("notes.index"))
    notes = services.list_notes(current_user)
    return render_template("notes/index.html", form=form, notes=notes)


@notes_bp.route("/<int:note_id>/delete", methods=["POST"])
@login_required
def delete(note_id):
    note = services.get_note(current_user, note_id)
    if note is None:
        abort(404)
        
    services.delete_note(note)
    flash("Nota borrada.", "info")
    return redirect(url_for("notes.index"))


from flask import render_template
from flask_login import current_user, login_required

from app.features.notes import notes_bp, services

@notes_bp.route("/")
@login_required
def index():
    return render_template("notes/index.html", notes=services.list_notes(current_user))
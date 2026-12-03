"""Feature notes: notas rápidas de cada usuario."""

from flask import Blueprint

# Vistas HTML (/notes/...)
notes_bp = Blueprint("notes", __name__, url_prefix="/notes", template_folder="templates")

# Se importa al final, a propósito: routes.py necesita que notes_bp ya exista.
from app.features.notes import routes # noqa: E402, F401
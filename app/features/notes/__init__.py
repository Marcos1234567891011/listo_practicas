"""Feature notes: notas rápidas de cada usuario."""

from flask import Blueprint

# Vistas HTML (/notes/...)
notes_bp = Blueprint("notes", __name__, url_prefix="/notes", template_folder="templates")
# API JSON (/api/notes/...)
notes_api_bp = Blueprint("notes_api", __name__, url_prefix="/api/notes")

# Se importa al final, a propósito: routes.py necesita que notes_bp ya exista.
from app.features.notes import api, routes  # noqa: E402, F401

"""Datos de ejemplo de la feature notes (se cargan con `flask seed-db`)."""

from app.features.auth import services as auth_services
from app.features.notes import services

DEMO_NOTES = [
    "Repasar el capítulo 4",
    "Traer el portátil cargado",
    "Preguntar por la defensa",
]


def seed():
    """Crea las notas de ejemplo para el usuario demo (si todavía no tiene ninguna)."""
    user = auth_services.get_user_by_email("demo@listo.app")
    if user is None or services.list_notes(user):
        return
    
    for text in DEMO_NOTES:
        services.create_note(user, text)
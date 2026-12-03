"""Lógica de negocio de la feature notes."""

from app.extensions import db
from app.features.notes.models import Note


def list_notes(user):
    """Notas del usuario, las más recientes primero."""
    query = db.select(Note).where(Note.user_id == user.id).order_by(Note.id.desc())
    return db.session.scalars(query).all()


def get_note(user, note_id):
    """Una nota del usuario, o None si no existe o es de otra persona."""
    note = db.session.get(Note, note_id)
    if note is None or note.user_id != user.id:
        return None
    return note


def create_note(user, text):
    note = Note(text=text.strip(), user_id=user.id)
    db.session.add(note)
    db.session.commit()
    return note


def delete_note(note):
    db.session.delete(note)
    db.session.commit()

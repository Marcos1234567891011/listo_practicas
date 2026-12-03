from flask import jsonify, request
from flask_login import current_user, login_required

from app.features.notes import services, notes_api_bp


@notes_api_bp.route("")  # GET /api/tasks
@login_required
def list_notes():
    notes = services.list_notes(current_user)
    return jsonify([note.to_dict() for note in notes])


@notes_api_bp.route("", methods=["POST"])
@login_required
def create_note():
    # Obtenemos el JSON de forma segura (devuelve None si no es un JSON válido)
    data = request.get_json(silent=True)
    
    # Validamos que se haya enviado un JSON y contenga la clave "text"
    if not data or "text" not in data:
        return jsonify({"error": "Se requiere un cuerpo JSON con el campo 'text'"}), 400
    
    # Creamos la nota usando los servicios
    note = services.create_note(current_user, data["text"])
    
    # Devolvemos la nota creada y el código 201 (Created)
    return jsonify(note.to_dict()), 201


@notes_api_bp.route("/<int:note_id>", methods=["DELETE"])
@login_required
def delete_note(note_id):
    # Buscamos la nota asegurándonos de que pertenece al usuario actual
    note = services.get_note(current_user, note_id)
    if note is None:
        return jsonify({"error": "Nota no encontrada"}), 404
    
    # Borramos la nota
    services.delete_note(note)
    
    # Devolvemos una respuesta vacía con el código 204 (No Content)
    return "", 204
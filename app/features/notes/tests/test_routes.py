from app.features.auth import services
from app.features.notes import services


def test_notes_require_login(client):
    response = client.get("/notes/")

    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]
  
    
def test_empty_list(logged_client):
    response = logged_client.get("/notes/")

    assert response.status_code == 200
    assert "Todavía no tienes notas." in response.get_data(as_text=True) 
    
    
def test_create_note(logged_client):
    # Probamos crear una nota enviando el formulario por POST
    response = logged_client.post("/notes/", data={"text": "Estudiar Flask para el examen"}, follow_redirects=True)
    
    assert response.status_code == 200
    # Verificamos el aviso flash y que la nota aparece en la página
    assert "Nota guardada." in response.get_data(as_text=True)
    assert "Estudiar Flask para el examen" in response.get_data(as_text=True)


def test_create_note_requires_text(logged_client):
    # Intentamos enviar una nota con el texto vacío
    response = logged_client.post("/notes/", data={"text": ""}, follow_redirects=True)
    
    assert response.status_code == 200
    # Verificamos que al estar vacía no se guarda y sigue apareciendo el texto de lista vacía
    assert "Todavía no tienes notas." in response.get_data(as_text=True)


def test_delete_note(logged_client):
    # 1. Primero creamos una nota para asegurarnos de que existe
    logged_client.post("/notes/", data={"text": "Nota temporal a borrar"})
    
    # 2. Realizamos la petición POST para borrarla (asumiendo que es la ID 1)
    response = logged_client.post("/notes/1/delete", follow_redirects=True)
    
    assert response.status_code == 200
    # Verificamos el mensaje de aviso y que ya no aparece en la página
    assert "Nota borrada." in response.get_data(as_text=True)
    assert "Nota temporal a borrar" not in response.get_data(as_text=True)


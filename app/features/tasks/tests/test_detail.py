from app.features.tasks import services

def test_detail_requires_login(client):
    assert client.get("/tasks/1").status_code == 302


def test_detail_invalid_task(logged_client, user):
    services.create_task(user, "Una")
    assert logged_client.get("/tasks/7").status_code == 404
    
    
def test_detail_valid_task(logged_client, user):
    services.create_task(user, "Una")
    assert logged_client.get("/tasks/1").status_code == 200
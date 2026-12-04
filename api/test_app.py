from app import app

def test_health():
    client = app.test_client()
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json['status'] == 'ok'

def test_documentos():
    client = app.test_client()
    response = client.get('/api/documentos')
    assert response.status_code == 200
    assert isinstance(response.json, list)

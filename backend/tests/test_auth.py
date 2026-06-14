import json

def test_register_citizen(client):
    response = client.post('/api/v1/auth/register', json={
        "email": "test@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    })
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data["message"] == "User registered successfully"
    assert data["user"]["email"] == "test@example.com"

def test_login_citizen(client):
    client.post('/api/v1/auth/register', json={
        "email": "testlogin@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    })
    
    response = client.post('/api/v1/auth/login', json={
        "email": "testlogin@example.com",
        "password": "password123"
    })
    assert response.status_code == 200
    assert "access_token" in json.loads(response.data)

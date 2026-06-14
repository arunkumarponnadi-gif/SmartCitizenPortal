import json

def test_get_users_unauthorized(client):
    response = client.get('/api/v1/users/')
    assert response.status_code == 401 # Missing JWT

def test_get_users_admin_only(client):
    # Register a citizen
    client.post('/api/v1/auth/register', json={
        "email": "citizen@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    })
    
    # Login
    login_res = client.post('/api/v1/auth/login', json={
        "email": "citizen@example.com",
        "password": "password123"
    })
    token = json.loads(login_res.data)["access_token"]
    
    # Attempt to access admin route
    response = client.get('/api/v1/users/', headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403 # Insufficient permissions

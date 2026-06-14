import json

def test_create_complaint(client):
    # Register and login
    client.post('/api/v1/auth/register', json={
        "email": "citizen2@example.com",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    })
    login_res = client.post('/api/v1/auth/login', json={
        "email": "citizen2@example.com",
        "password": "password123"
    })
    token = json.loads(login_res.data)["access_token"]
    
    # Create complaint
    response = client.post('/api/v1/complaints/', 
        data={
            "category": "Road Damage",
            "description": "Large pothole",
            "latitude": 12.0,
            "longitude": 77.0
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data["category"] == "Road Damage"
    assert data["status"] == "Pending"
    
def test_list_complaints(client):
    # Assuming the above citizen exists and has a token
    client.post('/api/v1/auth/register', json={"email":"c3@ex.com","password":"pwd","first_name":"f","last_name":"l"})
    login_res = client.post('/api/v1/auth/login', json={"email":"c3@ex.com","password":"pwd"})
    token = json.loads(login_res.data)["access_token"]
    
    response = client.get('/api/v1/complaints/', headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(json.loads(response.data), list)

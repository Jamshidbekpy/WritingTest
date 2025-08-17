def test_register_user(client):
    payload = {
        "email": "testuser@example.com",
        "password": "supersecure123"
    }

    response = client.post("/auth/register/", json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data["email"] == payload["email"]
    assert "password" not in data  

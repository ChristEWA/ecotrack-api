def test_register_and_get_user(client):
    payload = {"email":"alice@example.com", "password":"secret", "full_name":"Alice"}
    r = client.post("/api/v1/users/", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["email"] == "alice@example.com"
    uid = data["id"]
    r2 = client.get(f"/api/v1/users/{uid}")
    assert r2.status_code == 200
    assert r2.json()["email"] == "alice@example.com"

def test_login_fail(client):
    resp = client.post("/api/v1/auth/login", json={"email":"noone@example.com", "password":"bad"})
    assert resp.status_code == 401

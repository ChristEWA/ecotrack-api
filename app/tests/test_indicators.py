def test_create_indicator(client):
    payload = {"name":"pm25", "unit":"µg/m3", "value":12.3}
    r = client.post("/api/v1/indicators/", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "pm25"

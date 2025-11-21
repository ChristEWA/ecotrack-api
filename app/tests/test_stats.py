def test_stats_summary(client):
    r = client.get("/api/v1/stats/summary")
    assert r.status_code == 200
    data = r.json()
    assert "users" in data
    assert "indicators" in data

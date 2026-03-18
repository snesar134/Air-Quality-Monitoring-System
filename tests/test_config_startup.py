def test_startup_loads_config_and_sensors(client):
    response = client.get("/status")
    assert response.status_code == 200

    data = response.json()
    assert "uptime_seconds" in data
    assert data["status"] == "healthy"

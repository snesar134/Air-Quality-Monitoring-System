def test_status_endpoint(client):
    response = client.get("/status")
    assert response.status_code == 200

    data = response.json()
    assert "uptime_seconds" in data
    assert "active_sensors" in data


def test_welcome_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Project Aether" in response.text

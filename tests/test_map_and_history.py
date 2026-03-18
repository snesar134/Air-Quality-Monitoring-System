def test_map_endpoint(client):
    response = client.get("/map")
    assert response.status_code == 200
    assert "plotly" in response.text.lower()


def test_history_valid_sensor(client):
    response = client.get("/history/sensor_amsterdam_001")
    assert response.status_code == 200
    assert "plotly" in response.text.lower()


def test_history_invalid_sensor(client):
    response = client.get("/history/sensor_unknown_123")
    assert response.status_code == 404

def test_ingest_authorized_sensor(client):
    payload = {
        "sensor_id": "sensor_amsterdam_001",
        "readings": {"pm25": 42.5, "pm10": 55.0}
    }

    response = client.post("/ingest", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "success"
    assert data["sensor_id"] == payload["sensor_id"]


def test_ingest_unauthorized_sensor(client):
    payload = {
        "sensor_id": "sensor_hacker_999",
        "readings": {"pm25": 10}
    }

    response = client.post("/ingest", json=payload)
    assert response.status_code == 403


def test_ingest_invalid_reading(client):
    payload = {
        "sensor_id": "sensor_amsterdam_001",
        "readings": {"pm25": -5}
    }

    response = client.post("/ingest", json=payload)
    assert response.status_code == 400

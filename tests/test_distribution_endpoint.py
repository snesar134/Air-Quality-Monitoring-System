def test_distribution_valid_month(client):
    response = client.get("/distribution/2024/1")
    assert response.status_code == 200
    assert "plotly" in response.text.lower()


def test_distribution_invalid_month(client):
    response = client.get("/distribution/2024/13")
    assert response.status_code == 400


def test_distribution_no_data(client):
    response = client.get("/distribution/1900/1")
    assert response.status_code == 404

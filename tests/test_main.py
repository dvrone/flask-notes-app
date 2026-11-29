def test_index(client):
    assert client.get("/").status_code == 200


def test_health(client):
    response = client.get("/health")
    assert response.get_json() == {"status": "ok"}


def test_404_json_for_api(client):
    response = client.get("/api/does-not-exist")
    assert response.status_code == 404
    assert response.get_json()["error"] == "Not Found"

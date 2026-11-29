def test_notes_index(authenticated_client):
    response = authenticated_client.get("/notes/")
    assert response.status_code == 200


def test_notes_requires_login(client):
    response = client.get("/notes/")
    assert response.status_code == 302
    assert "/accounts/login" in response.headers["Location"]

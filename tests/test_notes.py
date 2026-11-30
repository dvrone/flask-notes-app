def test_notes_index(authenticated_client):
    response = authenticated_client.get("/notes/")
    assert response.status_code == 200


def test_notes_requires_login(client):
    response = client.get("/notes/")
    assert response.status_code == 302
    assert "/accounts/login" in response.headers["Location"]


def test_preview_requires_login(client):
    response = client.post(
        "/notes/preview",
        json={"content": "# Hello"},
    )

    assert response.status_code == 302


def test_preview_renders_markdown(authenticated_client):
    response = authenticated_client.post(
        "/notes/preview",
        json={"content": "# Hello\n\n**Markdown**"},
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "<h1>Hello</h1>" in data["html"]
    assert "<strong>Markdown</strong>" in data["html"]


def test_preview_sanitizes_xss(authenticated_client):
    response = authenticated_client.post(
        "/notes/preview",
        json={"content": '<script>alert("XSS")</script>'},
    )

    assert response.status_code == 200

    html = response.get_json()["html"]

    assert "<script>" not in html
    assert "</script>" not in html


def test_preview_rejects_invalid_content(authenticated_client):
    response = authenticated_client.post(
        "/notes/preview",
        json={"content": 123},
    )

    assert response.status_code == 400


def test_preview_rejects_large_content(authenticated_client):
    response = authenticated_client.post(
        "/notes/preview",
        json={"content": "a" * 100_001},
    )

    assert response.status_code == 413


def test_preview_requires_csrf(client, app):
    app.config["WTF_CSRF_ENABLED"] = True

    response = client.post(
        "/notes/preview",
        json={"content": "# Hello"},
    )

    assert response.status_code == 400

def test_profile_requires_login(client):
    response = client.get("/accounts/profile")
    assert response.status_code == 302
    assert "/accounts/login" in response.headers["Location"]


def test_register_login_logout(client):
    credentials = {"email": "user@example.com", "password": "s3cret-pass"}

    response = client.post("/accounts/register", data=credentials)
    assert response.status_code == 302  # registered and logged in
    assert client.get("/accounts/profile").status_code == 200

    client.post("/accounts/logout")
    assert client.get("/accounts/profile").status_code == 302

    bad = client.post("/accounts/login", data={**credentials, "password": "wrong"})
    assert bad.status_code == 200  # form re-rendered with an error

    good = client.post("/accounts/login", data=credentials)
    assert good.status_code == 302
    assert client.get("/accounts/profile").status_code == 200


def test_duplicate_email_rejected(client):
    credentials = {"email": "dup@example.com", "password": "s3cret-pass"}
    client.post("/accounts/register", data=credentials)
    client.post("/accounts/logout")
    again = client.post("/accounts/register", data=credentials)
    assert again.status_code == 200
    assert b"already registered" in again.data

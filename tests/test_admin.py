from apps.accounts.models import User
from core.extensions import db

PASSWORD = "s3cret-pass"


def _login_as(client, email, is_admin):
    user = User(email=email, is_admin=is_admin)
    user.set_password(PASSWORD)
    db.session.add(user)
    db.session.commit()
    client.post("/accounts/login", data={"email": email, "password": PASSWORD})


def test_admin_redirects_anonymous_to_login(client):
    response = client.get("/admin/")
    assert response.status_code == 302
    assert "/accounts/login" in response.headers["Location"]


def test_admin_forbidden_for_regular_user(client):
    _login_as(client, "user@example.com", is_admin=False)
    assert client.get("/admin/").status_code == 403
    assert client.get("/admin/users/").status_code == 403


def test_admin_open_for_admin_user(client):
    _login_as(client, "boss@example.com", is_admin=True)
    assert client.get("/admin/").status_code == 200
    assert client.get("/admin/users/").status_code == 200

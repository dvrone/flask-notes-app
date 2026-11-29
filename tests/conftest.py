import pytest

from core import create_app, extensions


@pytest.fixture()
def app():
    app = create_app("testing")
    db = getattr(extensions, "db", None)
    with app.app_context():
        if db is not None:
            db.create_all()
        yield app
        if db is not None:
            db.session.remove()
            db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def authenticated_client(client):
    credentials = {
        "email": "test@example.com",
        "password": "test-password",
    }

    client.post("/accounts/register", data=credentials)
    return client

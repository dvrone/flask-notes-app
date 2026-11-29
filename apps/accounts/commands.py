import click
from flask.cli import with_appcontext

from core.extensions import db

from .models import User


@click.command("createsuperuser", help="Create an administrator account.")
@click.option("--email", prompt=True)
@click.password_option()
@with_appcontext
def createsuperuser(email, password):
    email = email.strip().lower()
    if db.session.execute(db.select(User).filter_by(email=email)).scalar_one_or_none():
        raise click.ClickException(f"User {email} already exists.")
    user = User(email=email, is_admin=True)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    click.secho(f"Superuser {email} created.", fg="green")


commands = [createsuperuser]

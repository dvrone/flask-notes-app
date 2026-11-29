# Flask Notes App

A simple notes application built with Flask and powered by [FlaskForge](https://github.com/dvrone/flaskforge).

## Features

- User registration and authentication
- Create, view, edit, and delete notes
- Private notes for each user
- Admin panel
- Form validation and CSRF protection
- Database migrations
- Automated tests

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite, Flask-SQLAlchemy
- **Authentication:** Flask-Login
- **Forms:** Flask-WTF
- **Migrations:** Flask-Migrate
- **Admin:** Flask-Admin
- **Testing:** Pytest

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

Clone the repository:

```bash
git clone https://github.com/dvrone/flask-notes-app.git
cd flask-notes-app
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install FlaskForge and project dependencies:

```bash
pip install flaskforge-cli
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
```

Update `SECRET_KEY` in `.env` before running the application.

### Run the Application

```bash
python manage.py run
```

Open your browser at:

```text
http://127.0.0.1:5000
```

## Running Tests

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run the test suite:

```bash
pytest
```

## Project Structure

```text
flask-notes-app/
├── apps/
│   ├── accounts/
│   └── main/
├── config/
├── core/
├── migrations/
├── static/
├── templates/
├── tests/
├── .env.example
├── Dockerfile
├── manage.py
├── requirements.txt
├── requirements-dev.txt
└── wsgi.py
```

## Built with FlaskForge

This project was generated using [FlaskForge](https://github.com/dvrone/flaskforge), a CLI toolkit designed to simplify Flask application development.

It demonstrates how FlaskForge can help bootstrap a structured Flask application with authentication, database integration, an admin panel, and automated testing.

## License

See [LICENSE](LICENSE) for details.
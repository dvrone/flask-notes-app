# Flask Notes App

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Framework-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![FlaskForge](https://img.shields.io/badge/Scaffolded%20with-FlaskForge-8A2BE2)](https://github.com/dvrone/flaskforge)
[![License](https://img.shields.io/badge/License-See%20LICENSE-lightgrey)](LICENSE)

A lightweight and structured notes application built with **Flask** and scaffolded using [FlaskForge](https://github.com/dvrone/flaskforge), a CLI toolkit designed to simplify Flask application development.

The application provides user authentication, personal note management, database integration, an administration panel, and automated testing.

It also serves as a practical example of how FlaskForge can accelerate the initial setup of a Flask application while maintaining a clean and modular project structure.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Database Migrations](#database-migrations)
- [Running the Application](#running-the-application)
- [Running Tests](#running-tests)
- [Docker](#docker)
- [Security Considerations](#security-considerations)
- [Built with FlaskForge](#built-with-flaskforge)
- [Contributing](#contributing)
- [License](#license)

## Features

- **User Authentication** — User registration, login, and logout.
- **Notes Management** — Create, view, edit, and delete notes.
- **Private Notes** — Each user can access only their own notes.
- **Admin Panel** — Administrative interface powered by Flask-Admin.
- **Form Validation** — Server-side form validation using Flask-WTF.
- **CSRF Protection** — Protection against Cross-Site Request Forgery.
- **Database Integration** — SQLite database with SQLAlchemy ORM.
- **Database Migrations** — Schema versioning and migration management.
- **Automated Testing** — Application tests powered by Pytest.

## Tech Stack

| Component | Technology |
| --- | --- |
| Programming Language | Python |
| Web Framework | Flask |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask-Login |
| Forms & Validation | Flask-WTF |
| Database Migrations | Flask-Migrate |
| Admin Interface | Flask-Admin |
| Testing | Pytest |
| Project Scaffolding | FlaskForge |

## Project Structure

```text
flask-notes-app/
├── apps/
│   ├── accounts/          # Authentication and user management
│   └── main/              # Main application and notes
├── config/                # Application configuration
├── core/                  # Shared application components
├── migrations/            # Database migration files
├── static/                # CSS, JavaScript, and assets
├── templates/             # Jinja2 templates
├── tests/                 # Automated tests
├── .env.example           # Environment variable template
├── Dockerfile             # Docker configuration
├── manage.py              # Application management commands
├── requirements.txt       # Runtime dependencies
├── requirements-dev.txt   # Development dependencies
└── wsgi.py                # WSGI entry point
```

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.9 or later
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/dvrone/flask-notes-app.git
cd flask-notes-app
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

#### Linux / macOS

```bash
source .venv/bin/activate
```

#### Windows

```powershell
.venv\Scripts\activate
```

> [!TIP]
> Always use a virtual environment to isolate project dependencies and prevent conflicts with other Python installations.

### 3. Install Dependencies

Install FlaskForge:

```bash
pip install flaskforge-cli
```

Install application dependencies:

```bash
pip install -r requirements.txt
```

For development and testing:

```bash
pip install -r requirements-dev.txt
```

> [!NOTE]
> FlaskForge is the project scaffolding tool used to generate the initial application structure. Installing it is not necessarily required to run an already generated application if all runtime dependencies are installed.

## Configuration

Create your local environment file:

```bash
cp .env.example .env
```

Update the configuration in `.env` according to your environment.

Example:

```env
SECRET_KEY=replace-with-a-secure-random-secret
```

> [!IMPORTANT]
> Replace the example secret with a securely generated random value before running the application.

> [!WARNING]
> Never commit your actual `.env` file or expose secret keys, database credentials, or other sensitive configuration values in your repository.

## Database Migrations

Apply existing database migrations:

```bash
python manage.py db upgrade
```

This synchronizes the database schema with the available migration files.

> [!NOTE]
> The command above assumes the project's management CLI exposes the `db upgrade` command through Flask-Migrate.

## Running the Application

Start the development server:

```bash
python manage.py run
```

Once the server starts, open:

```text
http://127.0.0.1:5000
```

You can now register an account and start managing your personal notes.

> [!TIP]
> Use a separate development database when experimenting with schema changes or testing new features.

## Running Tests

Run the automated test suite:

```bash
pytest
```

For more detailed output:

```bash
pytest -v
```

To display test coverage, if `pytest-cov` is installed:

```bash
pytest --cov=apps --cov-report=term-missing
```

> [!NOTE]
> Make sure your test configuration uses an isolated test database rather than your development or production database.

## Docker

The repository includes a `Dockerfile` for containerization.

If Docker is configured with a suitable build context and startup command, build the image:

```bash
docker build -t flask-notes-app .
```

Run the container:

```bash
docker run -p 5000:5000 flask-notes-app
```

> [!IMPORTANT]
> Configure environment variables and persistent database storage appropriately before using Docker beyond local experimentation.

## Security Considerations

The application includes several security-related components:

- Flask-Login for session-based authentication.
- Flask-WTF for CSRF protection.
- Server-side form validation.
- User-specific note access.

Before deploying to production, consider the following:

- Use a strong, randomly generated `SECRET_KEY`.
- Disable Flask debug mode.
- Use HTTPS.
- Configure secure session cookies.
- Validate authorization on every note-related operation.
- Protect administrative routes.
- Use a production-ready WSGI server.
- Configure database backups and persistent storage.

> [!CAUTION]
> This project is intended as a learning and demonstration application. Its inclusion of security components does not automatically guarantee production readiness. Review the implementation and deployment configuration before exposing it to the public internet.

## Built with FlaskForge

This project was scaffolded using [FlaskForge](https://github.com/dvrone/flaskforge), a command-line toolkit designed to simplify and standardize Flask application development.

FlaskForge helps developers bootstrap structured Flask applications without manually creating repetitive project boilerplate.

### Why FlaskForge?

- **Structured Scaffolding** — Generate organized Flask project structures.
- **Modular Architecture** — Organize application functionality into independent modules.
- **Faster Development** — Reduce repetitive setup and configuration work.
- **Extensible Foundation** — Build upon an existing project structure.
- **Developer Experience** — Focus more on application logic and less on initial setup.

Flask Notes App demonstrates how FlaskForge can provide a practical starting point for a real Flask application.

**Explore FlaskForge:**

[GitHub Repository](https://github.com/dvrone/flaskforge)

## Contributing

Contributions, suggestions, and bug reports are welcome!

If you would like to improve the project:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Run the test suite.
5. Submit a pull request.

For significant changes, consider opening an issue first to discuss your ideas.

## License

This project is distributed under the terms of the license specified in the [LICENSE](LICENSE) file.

See the license file for details.

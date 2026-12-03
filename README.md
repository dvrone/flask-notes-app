# Flask Notes App

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Framework-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![FlaskForge](https://img.shields.io/badge/Scaffolded%20with-FlaskForge-8A2BE2)](https://github.com/dvrone/flaskforge)
[![Tests](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)
[![License](https://img.shields.io/badge/License-See%20LICENSE-lightgrey)](LICENSE)

🌐 **Live Demo:** [notesweb.pythonanywhere.com](https://notesweb.pythonanywhere.com/)

> [!NOTE]
> The application is deployed on PythonAnywhere. Visit the live demo to explore the application.

A feature-rich, modular notes application built with **Python and Flask**, scaffolded using [FlaskForge](https://github.com/dvrone/flaskforge) — a Django-like CLI toolkit for Flask application development.

Flask Notes App provides a structured environment for managing personal notes, with user authentication, Markdown rendering, internationalization, and administrative functionality.

The project demonstrates how FlaskForge can accelerate the development of real-world Flask applications by generating a maintainable architecture and integrating commonly used Flask extensions.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Architecture](#project-architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Database Migrations](#database-migrations)
- [Running the Application](#running-the-application)
- [Running Tests](#running-tests)
- [Internationalization](#internationalization)
- [Docker](#docker)
- [Security](#security)
- [Built with FlaskForge](#built-with-flaskforge)
- [Contributing](#contributing)
- [License](#license)

## Features

### Authentication & User Management

- User registration and authentication.
- Login and logout functionality.
- User profile management.
- Session-based authentication using Flask-Login.
- Protected application routes.

### Notes Management

- Create, view, edit, and delete notes.
- Private notes associated with individual users.
- Note descriptions and content.
- Markdown-based content formatting.
- Syntax highlighting support through Pygments.

### Administration

- Administrative interface powered by Flask-Admin.
- Custom administrative views.
- Access-controlled administration.

### Internationalization

- Multi-language application interface.
- Language selection and session-based language preferences.
- Translation management using Flask-Babel.
- Uzbek translation support.

### Security & Validation

- Server-side form validation.
- CSRF protection using Flask-WTF.
- Authentication and authorization.
- User-specific data access.

### Development & Testing

- Modular application architecture.
- Database migrations.
- Automated tests with Pytest.
- Docker support.
- Centralized application configuration.

## Tech Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| Web Framework | Flask |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask-Login |
| Forms & Validation | Flask-WTF |
| Database Migrations | Flask-Migrate |
| Admin Interface | Flask-Admin |
| Internationalization | Flask-Babel |
| Markdown Processing | Python-Markdown |
| Syntax Highlighting | Pygments |
| Testing | Pytest |
| Project Scaffolding | FlaskForge |
| Containerization | Docker |

## Project Architecture

The application follows a modular Flask architecture generated with FlaskForge.

### Application Modules

| Module | Responsibility |
| --- | --- |
| `accounts` | User authentication, registration, and profiles |
| `main` | Main application pages |
| `notes` | Note management, forms, models, and Markdown processing |

Each application module maintains its own views, models, templates, and related functionality.

### Core Components

| Component | Responsibility |
| --- | --- |
| `config/` | Application settings and environment configuration |
| `core/` | Shared extensions, utilities, mixins, and admin views |
| `migrations/` | Database schema versioning |
| `templates/` | Shared Jinja2 templates |
| `static/` | CSS and JavaScript assets |
| `translations/` | Application translation catalogs |
| `tests/` | Automated application tests |

## Project Structure

```text
flask-notes-app/
├── apps/
│   ├── accounts/
│   │   ├── templates/accounts/
│   │   ├── admin.py
│   │   ├── commands.py
│   │   ├── models.py
│   │   └── views.py
│   │
│   ├── main/
│   │   ├── templates/main/
│   │   └── views.py
│   │
│   └── notes/
│       ├── services/
│       │   └── markdown.py
│       ├── templates/notes/
│       ├── admin.py
│       ├── forms.py
│       ├── models.py
│       └── views.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── core/
│   ├── admin_views.py
│   ├── errors.py
│   ├── extensions.py
│   ├── mixins.py
│   └── __init__.py
│
├── migrations/
│   ├── versions/
│   ├── env.py
│   └── alembic.ini
│
├── static/
│   ├── css/
│   │   ├── pygments.css
│   │   └── pygments-dark.css
│   └── js/
│       └── theme.js
│
├── templates/
│   ├── errors/
│   ├── partials/
│   └── base.html
│
├── translations/
│   └── uz/
│       └── LC_MESSAGES/
│           ├── messages.mo
│           └── messages.po
│
├── tests/
│   ├── conftest.py
│   ├── test_accounts.py
│   ├── test_admin.py
│   ├── test_main.py
│   ├── test_markdown.py
│   └── test_notes.py
│
├── Dockerfile
├── babel.cfg
├── LICENSE
├── manage.py
├── messages.pot
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── wsgi.py
```

> [!NOTE]
> The `instance/` directory contains local application data, including the SQLite database. It is generated or populated at runtime and is not part of the application source structure.

## Getting Started

### Prerequisites

Make sure you have the following installed:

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

Activate the virtual environment:

#### Linux / macOS

```bash
source .venv/bin/activate
```

#### Windows

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

Install the application dependencies:

```bash
pip install -r requirements.txt
```

For development and testing, install the development dependencies:

```bash
pip install -r requirements-dev.txt
```

> [!TIP]
> Keep your development environment isolated using a virtual environment. This prevents dependency conflicts between projects.

## Configuration

The application uses centralized configuration through FlaskForge's settings architecture.

Review `config/settings.py` to understand the available configuration options.

Set a secure secret key through your environment configuration:

### Linux / macOS

```bash
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

### Windows PowerShell

```powershell
$env:SECRET_KEY = "your-secure-random-secret"
```

> [!IMPORTANT]
> Always use a securely generated secret key. Never expose production credentials or commit sensitive configuration values to version control.

## Database Migrations

The project uses Flask-Migrate to manage database schema changes.

Apply the existing migrations:

```bash
python manage.py migrate
```

To generate a new migration after changing your models:

```bash
python manage.py makemigrations -m "describe_your_changes"
```

Apply the new migration:

```bash
python manage.py migrate
```

> [!NOTE]
> Existing migration files are included in the repository. You normally only need to run `migrate` when setting up an existing checkout.

## Running the Application

Start the development server:

```bash
python manage.py runserver
```

By default, the FlaskForge development server runs at:

```text
http://127.0.0.1:8000
```

You can also use FlaskForge's built-in `run` command:

```bash
python manage.py run
```

For administrative access, create an administrator account if you have not already done so:

```bash
python manage.py createsuperuser
```

> [!TIP]
> Use the development server only for local development. For production, deploy the application through a production-ready WSGI server.

## Running Tests

The project includes automated tests covering its main application modules.

### Run the Full Test Suite

```bash
pytest
```

Alternatively, use FlaskForge's test command:

```bash
python manage.py test
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Individual Test Modules

```bash
pytest tests/test_accounts.py
pytest tests/test_admin.py
pytest tests/test_main.py
pytest tests/test_markdown.py
pytest tests/test_notes.py
```

> [!IMPORTANT]
> FlaskForge's `python manage.py test` command runs tests with `APP_ENV=testing` and an isolated in-memory SQLite database, with CSRF and rate limits disabled for testing. This prevents the test suite from modifying your development database.

## Internationalization

The application uses [Flask-Babel](https://python-babel.github.io/flask-babel/) to support multiple interface languages.

Translation resources are maintained in the `translations/` directory.

Current translation structure:

```text
translations/
└── uz/
    └── LC_MESSAGES/
        ├── messages.po
        └── messages.mo
```

- `messages.po` contains human-readable translations.
- `messages.mo` contains compiled translation catalogs.
- `babel.cfg` defines the extraction configuration.
- `messages.pot` contains the translation template.

The application also supports language selection and session-based language preferences.

> [!NOTE]
> Uzbek is currently included as a translation language. Additional languages can be introduced by adding their respective translation catalogs.

## Docker

The repository includes a `Dockerfile` for containerization.

Build the Docker image:

```bash
docker build -t flask-notes-app .
```

> [!IMPORTANT]
> Before running the application in a container, configure the required environment variables and ensure that application data is stored persistently.

## Security

Security is an important part of the application's architecture.

The project incorporates:

- Flask-Login for authentication and session management.
- Flask-WTF for form validation and CSRF protection.
- User-specific note access.
- Administrative views with access-control support.
- Centralized application configuration.

### Production Considerations

Before deploying the application to production:

- Generate a strong `SECRET_KEY`.
- Disable debug mode.
- Use HTTPS.
- Configure secure session cookies.
- Review authentication and authorization logic.
- Protect administrative endpoints.
- Use a production-ready WSGI server.
- Configure database backups.
- Keep dependencies updated.

> [!CAUTION]
> This project is intended for learning, experimentation, and demonstration purposes. The presence of security-related extensions does not automatically guarantee production readiness. Review the complete implementation and deployment configuration before exposing the application to the public internet.

## Built with FlaskForge

[FlaskForge](https://github.com/dvrone/flaskforge) is a Django-like CLI toolkit designed to simplify Flask application development.

It provides a structured foundation for Flask projects, including:

- Application factory architecture.
- Environment-specific configuration.
- Django-style `INSTALLED_APPS`.
- Modular application registration.
- Flask extension integration.
- Database migration support.
- Automated testing infrastructure.
- Docker configuration.
- Built-in project management commands.

### Why FlaskForge?

Traditional Flask projects often require developers to manually configure application factories, extensions, directory structures, and development tooling.

FlaskForge automates much of this initial setup, allowing developers to spend more time building application features.

Flask Notes App demonstrates how FlaskForge can be used to bootstrap and extend a practical Flask application.

**Explore FlaskForge:**

[![FlaskForge](https://img.shields.io/badge/GitHub-FlaskForge-181717?logo=github)](https://github.com/dvrone/flaskforge)

Repository: <https://github.com/dvrone/flaskforge>

## Contributing

Contributions, suggestions, and bug reports are welcome!

If you would like to contribute:

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feat/your-feature
   ```

3. Implement your changes.
4. Run the test suite:

   ```bash
   pytest
   ```

5. Commit your changes:

   ```bash
   git commit -m "feat: add your feature"
   ```

6. Push your branch and open a Pull Request.

For major changes, please open an issue first to discuss the proposed improvements.

## License

This project is distributed under the terms of the license specified in the [LICENSE](LICENSE) file.

See the license file for details.

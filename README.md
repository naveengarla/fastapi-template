# FastAPI Enterprise Template

A state-of-the-art, enterprise-grade FastAPI template repository designed for scalability, maintainability, and performance.

## Features

- **Modern Python**: Python 3.11+
- **FastAPI**: High performance, easy to learn, fast to code, ready for production.
- **Async SQLAlchemy 2.0**: Modern ORM with async support.
- **PostgreSQL**: Robust relational database.
- **Alembic**: Database migrations.
- **Pydantic v2**: Data validation and settings management.
- **Poetry**: Dependency management and packaging.
- **Docker & Docker Compose**: Containerization for development and production.
- **Structlog**: Structured logging (JSON in production).
- **Domain-Driven Design (DDD)**: Modular architecture by domain.
- **Authentication**: OAuth2 with Password flow and JWT.
- **Background Tasks**: Celery + Redis for long-running jobs (refactored into domains).
- **Testing**: Pytest with async support.
- **Linting**: Ruff for fast linting and formatting.

## Project Structure

```
src/app/
├── api/            # API endpoints and dependencies
├── core/           # Core configuration (Config, DB, Logging, Security)
├── domains/        # Business domains (e.g., Users)
│   └── users/      # User domain components (Model, Schema, Service, Repo)
├── schemas/        # Common Pydantic schemas
└── main.py         # Application entry point
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (if running locally without Docker)
- Poetry (optional, for local dev)

### Run with Docker (Recommended)

1. **Build and start the services:**
   ```bash
   docker-compose up --build
   ```

2. **Access the API documentation:**
   Open [http://localhost:8000/docs](http://localhost:8000/docs) in your browser.

### Local Development

1. **Install dependencies:**
   ```bash
   poetry install
   ```

2. **Start the database:**
   ```bash
   docker-compose up -d db
   ```

3. **Run migrations:**
   ```bash
   poetry run alembic upgrade head
   ```

4. **Start the application:**
   ```bash
   poetry run uvicorn app.main:app --reload
   ```

## Development

### Running Tests

```bash
poetry run pytest
```

### Creating Migrations

After modifying models:
```bash
poetry run alembic revision --autogenerate -m "Description of changes"
poetry run alembic upgrade head
```

### Background Tasks

To run the background worker:
```bash
docker-compose up -d worker
```
Domain-specific tasks are defined in `src/app/domains/<domain>/tasks.py` and triggered via API endpoints.

## Database Options

### Using SQLite (For Testing/Dev)
This template uses SQLAlchemy, which is database-agnostic. To use SQLite instead of PostgreSQL:

1. **Install aiosqlite**:
   ```bash
   poetry add aiosqlite
   ```
2. **Update `.env`**:
   ```bash
   SQLALCHEMY_DATABASE_URI=sqlite+aiosqlite:///./app.db
   ```
   *Note: SQLite does not support all PostgreSQL features (e.g., some JSON operations or array types), but it works great for standard CRUD.*

## Future Work / Roadmap

To make this template truly "Enterprise Complete", the following features are planned or recommended for specific use cases:

- **Caching**: Integration with Redis for caching expensive API responses.
- **Background Tasks**: Integration with Celery or ARQ for async job processing (email sending, report generation).
- **Rate Limiting**: Middleware to prevent API abuse (e.g., using `slowapi`).
- **Observability**: OpenTelemetry instrumentation for tracing and Prometheus metrics.
- **Pagination**: Cursor-based pagination for high-performance large datasets (currently using offset/limit).
- **File Storage**: Integration with AWS S3 or MinIO for file uploads.
- **RBAC**: Granular Role-Based Access Control (currently has basic User/Superuser roles).

## License

MIT

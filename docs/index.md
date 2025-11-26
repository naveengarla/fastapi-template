# Welcome to FastAPI Enterprise Template

This is the documentation for the **FastAPI Enterprise Template**, a robust foundation for building scalable and maintainable web applications.

## Key Features

*   **FastAPI**: High performance, easy to learn, fast to code, ready for production.
*   **Async SQLAlchemy 2.0**: Modern ORM with async support.
*   **Domain-Driven Design (DDD)**: Modular architecture by domain.
*   **Celery & Redis**: Background task processing.
*   **Docker**: Containerization for development and production.

## Getting Started

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/fastapi-enterprise-template.git
    ```
2.  **Start with Docker**:
    ```bash
    docker-compose up --build
    ```
3.  **Access API Docs**:
    Open [http://localhost:8000/docs](http://localhost:8000/docs).

## Project Structure

The project follows a modular structure:

```
src/app/
├── api/            # API Router and Dependencies
├── core/           # Core Config, DB, Logging, Security
├── domains/        # Business Logic Modules
│   └── users/      # User Domain
│   └── items/      # Items Domain (Sample)
├── schemas/        # Shared Schemas
└── main.py         # App Entry Point
```

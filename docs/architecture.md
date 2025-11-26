# Architecture Overview

This project adopts **Domain-Driven Design (DDD)** principles to organize code by business domain rather than technical layer.

## Domain Modules

Each domain (e.g., `users`, `items`) is self-contained and typically includes:

*   **`models.py`**: SQLAlchemy database models.
*   **`schemas.py`**: Pydantic models for validation and serialization.
*   **`repository.py`**: Data access layer (CRUD operations).
*   **`service.py`**: Business logic and orchestration.
*   **`router.py`**: API endpoints.
*   **`tasks.py`**: Background tasks (Celery).

## Background Tasks

Long-running operations are handled asynchronously using **Celery** and **Redis**.

*   **Broker**: Redis is used as the message broker.
*   **Worker**: A dedicated Docker container runs the Celery worker.
*   **Trigger**: Tasks are triggered from API endpoints (e.g., `POST /items/{id}/process`) and executed by the worker.

## Database

*   **PostgreSQL**: The primary relational database.
*   **SQLAlchemy (Async)**: Used for ORM.
*   **Alembic**: Handles database migrations.

## Security

*   **OAuth2**: Implemented with Password Flow.
*   **JWT**: Stateless authentication using JSON Web Tokens.
*   **Password Hashing**: Bcrypt is used for secure password storage.

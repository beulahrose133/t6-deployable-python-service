# Technical Documentation – Deployable Task Service

## Architecture
Client → FastAPI (uvicorn) → SQLAlchemy → SQLite (default) or PostgreSQL

## Configuration
| Variable | Default | Purpose |
|---|---|---|
| DATABASE_URL | sqlite:///./data/tasks.db | database connection |
| LOG_LEVEL | INFO | logging level |

## Testing
`pytest -q` runs CRUD, search/filter/pagination, stats and validation tests against a temporary SQLite DB.

## Containerisation
Multi-stage Dockerfile (small final image), non-root user, health check on `/health`, data volume for SQLite.

## Deployment
```bash
docker compose up --build                 # SQLite, http://localhost:8000/docs
docker compose --profile pg up --build    # PostgreSQL variant on :8001
```
Cloud: push the image to any registry and run it on Render / Railway / Azure Web App / AWS ECS.
Set `DATABASE_URL` as an environment variable on the platform.

## CI
GitHub Actions (`.github/workflows/ci.yml`) installs dependencies, runs the tests and builds the Docker image on every push.

## Troubleshooting
- Port busy → change the left side of `ports` in docker-compose.yml
- DB connection refused (pg profile) → wait for the `db` container, then restart `api-pg`

# T6 – Containerized, Tested and Deployed Python Application

The task API (FastAPI + SQLAlchemy) packaged for deployment.

- Multi-stage `Dockerfile`, non-root user, health check
- `docker-compose.yml` (SQLite volume; optional PostgreSQL profile)
- `pytest` test-suite + GitHub Actions CI (test + docker build)
- Full technical documentation: [`docs/TECHNICAL_DOCUMENTATION.md`](docs/TECHNICAL_DOCUMENTATION.md)

```bash
docker compose up --build      # http://localhost:8000/docs
pytest -q
```

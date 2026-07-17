# CodaReach

Cold outreach platform built with FastAPI and React.

## Development

See `PROJECT_SPECIFICATION.md` for architectural details.

## Phase 1 – Foundation

- FastAPI application with health endpoint
- Logging (console + file)
- CORS and exception handling
- SQLAlchemy engine & session (no models yet)
- Environment configuration via `.env`

## How to run

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
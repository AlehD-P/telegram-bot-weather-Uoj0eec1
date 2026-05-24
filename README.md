# Telegram Weather Bot

Telegram bot for delivering weather forecasts via the `/weather` command.

## What it does

- Users register the bot in Telegram and interact with it through chat commands
- `/weather <city>` resolves a city name and returns a forecast
- `/weather <latitude,longitude>` fetches a forecast directly by coordinates
- `/weather` can reuse a saved location if one exists
- Weather data is fetched from a configurable public API provider
- Saved user locations are persisted in PostgreSQL

## Current status

This repository contains the backend-first implementation of the weather bot. Mini App / frontend functionality is out of scope for the current version.

## Key components

| Component | Purpose |
|---|---|
| Backend API | FastAPI application handling Telegram webhooks and health endpoints |
| Bot logic | Parses Telegram updates and routes bot commands |
| Weather provider | Resolves city names and fetches forecast data from a public API |
| Persistence | SQLAlchemy + Alembic schema for users and saved locations |
| Deployment assets | Apache, systemd, and webhook helper scripts |

## Setup

### Backend

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -e .
```

### Environment

Copy the example environment file and set values as needed:

```bash
cp deploy/.env.example .env
```

Important variables:

- `BOT_TOKEN`
- `BOT_WEBHOOK_SECRET`
- `DATABASE_URL`
- `APP_PUBLIC_BASE_URL`
- `WEATHER_PROVIDER`
- `WEATHER_API_BASE_URL`
- `WEATHER_API_KEY`
- `DEFAULT_WEATHER_UNITS`
- `DEFAULT_WEATHER_LANGUAGE`

## Running locally

```bash
cd backend
. .venv/bin/activate
uvicorn app.main:app --reload
```

## Useful notes

- `GET /health` checks liveness
- `GET /ready` checks dependency readiness
- Telegram webhook handling is under `backend/app/api/routes_telegram.py`
- Weather lookup logic is under `backend/app/services/weather_provider.py`
- Saved locations are handled by `backend/app/services/location_service.py`

## Documentation

See `docs/` for the project brief, PRD, architecture, security, testing requirements, and runbook.

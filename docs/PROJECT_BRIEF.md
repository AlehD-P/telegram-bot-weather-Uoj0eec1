<!-- docs/PROJECT_BRIEF.md -->

# Project Brief: Telegram Weather Forecast Bot

## Related Documents

| Document | Purpose |
|---|---|
| `PROJECT_BRIEF.md` | Project context and goals |
| `PRD.md` | Product requirements |
| `ARCHITECTURE.md` | Technical architecture |
| `RUNBOOK.md` | Operations and deployment |
| `CODING_STANDARDS.md` | Coding conventions |
| `TESTING_REQUIREMENTS.md` | Testing expectations |
| `SECURITY_REQUIREMENTS.md` | Security controls |

## 1. Purpose

Build a Telegram bot that helps users get weather forecasts by sending the `/weather` command with optional arguments.

The bot should:

- let Telegram users register and interact with the bot through BotFather
- accept `/weather` requests with optional location arguments
- use a user's shared or saved location when available
- fetch forecast data from a public weather API provider
- return a concise, useful forecast inside Telegram
- persist minimal user and preference data needed for the experience

The product is a backend-first Telegram bot. Mini App / frontend functionality is out of scope for the current version.

## 2. Target Platform

The application targets Telegram users interacting through:

- Bot commands
- Bot messages
- Location sharing
- Optional command arguments

Primary integration method:

- Telegram Bot API over HTTPS webhooks

Forecast delivery happens in chat messages; no browser-based UI is required for the initial version.

## 3. Minimal Architecture

### Required Components

| Component | Purpose |
|---|---|
| Telegram account | Used to create and manage the bot through BotFather |
| Telegram bot | Public Telegram-facing application identity |
| API server | Public HTTPS endpoint for Telegram webhook requests |
| Backend service | Python application handling bot logic and APIs |
| Weather API provider | Public service used to retrieve forecast data |
| PostgreSQL database | Stores users, sessions, updates, app state, and metadata |
| Git repository | Source control and AI-agent context |

### Optional Components

| Component | Purpose |
|---|---|
| Secrets store | Secure credential management |
| Admin console | Operational and management UI |
| Centralized logging | Aggregated runtime logs |
| Monitoring | Health, metrics, alerts, and availability checks |
| Mini App frontend | Future UI layer, not part of the initial weather bot scope |

## 4. Preferred Technology Stack

### Backend

- Python 3.11+
- FastAPI
- SQLAlchemy 2.x or SQLModel
- Alembic
- Uvicorn or Gunicorn with Uvicorn workers

### Frontend

- Node.js LTS
- TypeScript
- HTML5
- CSS3
- JavaScript
- Vite
- Telegram Web Apps SDK

### Database

- PostgreSQL

### Infrastructure

Preferred defaults:

- Ubuntu 22.04
- AWS
- GitHub
- Apache2
- Let’s Encrypt
- Local storage for development
- S3-compatible storage for production

## 5. Runtime Flow

### Bot Webhook Flow

1. User registers the bot in Telegram and sends `/weather` with optional arguments.
2. Telegram sends an HTTPS webhook request to the backend.
3. Reverse proxy forwards the request to the Python API service.
4. Backend validates the request.
5. Dispatcher routes the update to the correct handler.
6. Business logic resolves location from command arguments, saved preferences, or shared Telegram location.
7. Backend requests forecast data from the configured public weather API provider.
8. Backend sends the weather forecast response through the Telegram Bot API.

## 6. Security Baseline

The platform must:

- Use HTTPS in production
- Keep secrets outside git
- Validate Telegram webhook secret token in production
- Treat all user input as untrusted
- Use least-privilege database credentials
- Avoid logging secrets or raw authentication payloads
- Fail fast on invalid configuration

Detailed controls are defined in `SECURITY_REQUIREMENTS.md`.

## 7. Recommended Repository Structure

```text
repo/
  README.md

  docs/
    PROJECT_BRIEF.md
    PRD.md
    ARCHITECTURE.md
    RUNBOOK.md
    CODING_STANDARDS.md
    TESTING_REQUIREMENTS.md
    SECURITY_REQUIREMENTS.md

  backend/
    app/
      main.py
      config.py
      logging.py

      api/
      bot/
      db/
      models/
      repositories/
      services/
      storage/
      tests/

    alembic/
    pyproject.toml
    Dockerfile

  frontend/
    src/
    public/
    package.json
    tsconfig.json
    vite.config.ts

  deploy/
    apache/
    systemd/
    scripts/
    docker-compose.yml
    .env.example

  .github/
    workflows/

```

## 8. Development Priorities

1. Register bot through BotFather.
2. Create backend service skeleton.
3. Add health and readiness endpoints.
4. Implement Telegram webhook endpoint.
5. Implement `/start`, `/help`, and `/weather`.
6. Add weather API integration.
7. Add location handling and user preference persistence.
8. Add PostgreSQL persistence.
9. Add structured logging.
10. Add deployment assets.
11. Add CI and automated tests.

## 9. Non-Goals for Initial Version

Initial version does not include:

- MTProto client implementation
- User account automation
- Payment processing
- Multi-region deployment
- Full SaaS tenancy
- Advanced analytics
- Complex admin console
- Telegram Mini App frontend
- Rich web UI beyond chat responses

Admin functionality is optional and may be added later.

## 10. AI Agent Guidance

When generating code:

- Prefer small, explicit modules
- Keep Telegram-specific code isolated
- Keep business logic independent from HTTP/webhook transport
- Use typed schemas and models
- Include migrations for schema changes
- Include tests with feature work
- Do not hardcode credentials
- Do not use polling unless explicitly required
- Keep local development runnable with Docker Compose
- Keep weather-provider integration isolated behind a service interface

<!-- docs/PRD.md -->

# Product Requirements Document: Telegram Weather Forecast Bot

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

## 1. Product Summary

Build a Telegram weather forecast bot that allows users to register the bot in Telegram and request weather forecasts using the `/weather` command with optional arguments.

The bot should:

- accept Telegram Bot API webhook updates
- resolve weather lookup location from command arguments, saved preferences, or shared Telegram location
- fetch current and forecast weather data from a configurable public weather API provider
- return concise, useful forecast responses inside Telegram chat
- persist only the user and preference data needed for the experience

The initial product is backend-first. Telegram Mini App / frontend functionality is out of scope for the MVP.

## 2. Goals

### 2.1 Primary Goals

- Provide a working Telegram bot connected through HTTPS webhooks.
- Support `/weather` with optional arguments.
- Resolve forecast location from command input, saved preferences, or Telegram location sharing.
- Integrate with a public weather API provider.
- Persist users and weather-related preferences needed for repeat use.
- Provide a repository structure suitable for human and AI-assisted development.
- Support deployment to Ubuntu 22.04 using Apache2 and Let’s Encrypt.
- Keep secrets outside source control.

### 2.2 Secondary Goals

- Add structured logging.
- Add monitoring hooks.
- Prepare for future admin tooling.
- Prepare for AWS deployment.
- Prepare for future UI enhancements, if needed.

## 3. Users

### 3.1 Telegram End User

A Telegram user who interacts with the bot through commands, messages, and optional location sharing.

### 3.2 Application Administrator

A technical or operational user who manages configuration, checks health, reviews logs, and maintains deployment.

### 3.3 Developer or AI Coding Agent

A human or AI development agent extending the codebase using repository documentation, typed interfaces, tests, and clear module boundaries.

## 4. Assumptions

- The bot is registered through BotFather.
- The backend receives updates using Telegram webhooks.
- A public HTTPS endpoint is available.
- PostgreSQL is available to the backend.
- A public weather API provider is available.
- Python is used for backend code.
- Git is used for source control.

## 5. Functional Requirements

### 5.1 Bot Registration and Configuration

#### Requirements

- Bot must be registered through BotFather.
- Bot token must be provided through environment configuration.
- Bot token must not be committed to git.
- Project must include a documented webhook registration process.
- Webhook URL must use HTTPS in production.

#### Acceptance Criteria

- Developer can configure bot token locally.
- Developer can register the webhook.
- Telegram can deliver updates to the backend.
- `/start` returns a valid response.

### 5.2 Telegram Webhook Endpoint

#### Requirements

- Backend must expose a public webhook endpoint.
- Endpoint must accept Telegram Bot API update payloads.
- Endpoint must validate payload structure.
- Endpoint must validate Telegram webhook secret token in production.
- Endpoint must respond quickly.
- Invalid requests must return appropriate HTTP errors.

#### Acceptance Criteria

- Valid update returns HTTP 200.
- Invalid payload returns HTTP 400.
- Invalid webhook secret returns HTTP 401 or 403.
- Supported updates are dispatched to bot handlers.
- Webhook behavior is covered by automated tests.

### 5.3 Bot Commands

#### Initial Commands

| Command | Behavior |
|---|---|
| `/start` | Creates or updates user record and returns welcome message |
| `/help` | Returns available commands, weather usage, and location guidance |
| `/weather` | Returns a weather forecast for the requested or saved location |

#### Requirements

- Commands must be routed through a dispatcher.
- Command handlers must be testable independently.
- Unknown commands must receive a clear fallback response.
- Telegram user identity must be persisted or updated where appropriate.
- `/weather` must support optional arguments such as a city name, coordinates, or a request to use the user's shared or saved location.
- When location is missing or ambiguous, the bot must ask the user to clarify or share location.

#### Acceptance Criteria

- `/start`, `/help`, `/weather`, and unknown command fallback work.
- User record is created or updated in PostgreSQL.
- Command handlers have unit tests.

### 5.4 Weather Lookup and Forecast Delivery

#### Requirements

- `/weather` must resolve a forecast location from optional command arguments, saved preferences, or Telegram-provided location data.
- The bot must integrate with a configurable public weather API provider.
- The bot must handle provider timeouts, invalid responses, and missing forecast data gracefully.
- Forecast responses must be concise, readable, and suitable for Telegram chat.
- The bot should support at minimum current conditions and a short forecast summary.
- If the user has not provided a location, the bot must prompt for a city name or Telegram location sharing.

#### Acceptance Criteria

- `/weather` returns a useful forecast for a valid location input.
- `/weather` can reuse a saved location when no argument is provided.
- Missing or invalid location input produces a clear user-facing prompt.
- Weather provider failures are reported without exposing internal details.

### 5.5 Backend API

#### Initial Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /health` | Process liveness |
| `GET /ready` | Dependency readiness |
| `POST /telegram/webhook` | Telegram update receiver |
| `GET /api/me` | Current user/profile data for bot-related sessions |
| `POST /api/weather/lookup` | Internal weather lookup endpoint or service adapter |

#### Requirements

- API must use typed request and response schemas.
- API must separate transport logic from business logic.
- API must expose health and readiness endpoints.
- API must document endpoints through OpenAPI if FastAPI is used.
- Weather provider access should be encapsulated behind a service boundary.

#### Acceptance Criteria

- `/health` works without database dependency.
- `/ready` verifies required dependencies.
- Bot-related endpoints reject unauthenticated requests where applicable.
- API schemas are typed.

### 5.6 Persistence

#### Initial Entities

| Entity | Purpose |
|---|---|
| User | Telegram user identity and profile metadata |
| Chat | Telegram chat metadata |
| Session | Bot or Mini App session state |
| UpdateLog | Incoming Telegram update metadata |
| AuditLog | Security and administrative events |
| UserLocation | Saved user location or weather preference |

#### Requirements

- Use PostgreSQL.
- Use migrations for schema changes.
- Store Telegram user ID as stable external identifier.
- Store UTC timestamps.
- Avoid unnecessary personal data.
- Store raw Telegram updates only if explicitly enabled.
- Store only the minimum location data required to serve weather requests.

#### Acceptance Criteria

- Schema is created through migrations.
- `/start` persists user data.
- `/weather` can persist or reuse a user preference for location when appropriate.
- Update metadata is persisted where configured.
- Tests can run against an isolated test database.

### 5.7 File Storage

File storage is optional and not required for the weather bot MVP.

#### Requirements

- Provide storage abstraction.
- Support local filesystem storage for development.
- Support or prepare for S3-compatible storage in production.
- Store file metadata in PostgreSQL.
- Never expose raw internal filesystem paths to users.

#### Acceptance Criteria

- Backend can save and retrieve a test file.
- Storage backend is configurable.
- File metadata is persisted.

### 5.8 Configuration and Secrets

#### Requirements

- Use environment-based configuration.
- Provide `.env.example`.
- Do not commit `.env`.
- Validate required configuration at startup.
- Support future AWS Secrets Manager or HashiCorp Vault integration.

#### Minimum Configuration Variables

```text
APP_ENV=
APP_PUBLIC_BASE_URL=

BOT_TOKEN=
BOT_WEBHOOK_SECRET=

DATABASE_URL=

FILE_STORAGE_PROVIDER=
LOCAL_FILE_STORAGE_PATH=

WEATHER_PROVIDER=
WEATHER_API_KEY=
WEATHER_API_BASE_URL=
DEFAULT_WEATHER_UNITS=
DEFAULT_WEATHER_LANGUAGE=

AWS_REGION=
S3_BUCKET=

LOG_LEVEL=
```

#### Acceptance Criteria

- Missing critical configuration fails fast.
- `.env.example` contains all required variables.
- Secret values are masked in logs.
- Weather provider configuration is validated at startup.

### 5.9 Logging

#### Requirements

- Use structured logs where practical.
- Include request or correlation IDs where practical.
- Log webhook processing metadata.
- Log command handling results.
- Log weather lookup results and provider failures at an appropriate level.
- Log errors with stack traces.
- Never log secrets.

#### Acceptance Criteria

- Failed webhook handling is visible in logs.
- Logs are machine-readable or consistently formatted.
- Sensitive values are not logged.

### 5.10 Monitoring and Health

#### Requirements

- Provide `/health`.
- Provide `/ready`.
- Track startup and shutdown.
- Track database availability.
- Track webhook failures.
- Track weather provider availability where practical.

#### Acceptance Criteria

- `/health` returns success when the process is alive.
- `/ready` fails when required dependencies are unavailable.
- Deployment can use health endpoints.

### 5.11 Admin Console

Admin console is optional for the initial version.

Future capabilities may include:

- User listing
- Session listing
- Recent update inspection
- File metadata inspection
- Application status view
- Safe maintenance operations

Admin routes must require authentication and authorization when implemented.

## 6. Non-Functional Requirements

### 6.1 Security

Security requirements are defined in `SECURITY_REQUIREMENTS.md`.

At minimum:

- HTTPS in production
- Webhook secret validation
- Secrets outside git
- Input validation
- Least-privilege credentials
- Weather API request timeouts and graceful degradation

### 6.2 Reliability

- Webhook endpoint must respond quickly.
- Long-running work should be moved to workers in future versions.
- Failed processing must be logged.
- Critical handlers should be idempotent where practical.

### 6.3 Maintainability

- Use typed models.
- Keep business logic separate from transport logic.
- Use migrations for database changes.
- Include automated tests.

### 6.4 Deployment

Target deployment:

- Ubuntu 22.04
- Apache2 reverse proxy
- Let’s Encrypt TLS
- Python backend service
- PostgreSQL
- Optional S3-compatible file storage

## 7. Implementation Milestones

### 7.1 Milestone 1: Repository Bootstrap

Deliverables:

- Repository structure
- FastAPI skeleton
- `.env.example`
- Docker Compose
- Basic README

Acceptance criteria:

- Backend starts locally.
- Frontend builds locally.
- PostgreSQL starts locally.
- `/health` works.

### 7.2 Milestone 2: Telegram Webhook MVP

Deliverables:

- Webhook endpoint
- Telegram update schemas
- Command dispatcher
- `/start`
- `/help`
- `/weather`
- Webhook registration script or documented command

Acceptance criteria:

- Telegram can call webhook.
- `/start` returns response.
- `/weather` returns a forecast response.
- Unknown command fallback works.
- Basic tests pass.

### 7.3 Milestone 3: Database Persistence

Deliverables:

- Database connection layer
- Alembic migrations
- User, Chat, Session, UpdateLog tables
- UserLocation or preference storage
- Repository layer

Acceptance criteria:

- `/start` creates or updates user.
- `/weather` can persist a preferred location when applicable.
- Migration applies cleanly.
- Repository tests pass.

### 7.4 Milestone 4: Weather Provider Integration

Deliverables:

- Weather provider adapter/service
- Forecast parsing and formatting logic
- Provider error handling and fallback behavior

Acceptance criteria:

- Bot can retrieve a forecast from the configured provider.
- Provider failures are handled gracefully.
- Weather lookup logic has automated tests.

### 7.5 Milestone 5: Deployment Baseline

Deliverables:

- Apache2 configuration
- Let’s Encrypt setup
- systemd service files or container deployment files
- Production environment documentation
- Logging configuration

Acceptance criteria:

- App runs on Ubuntu 22.04.
- HTTPS endpoint is reachable.
- Telegram webhook is registered.
- Health checks work.

### 7.6 Milestone 6: Storage and Operations

Deliverables:

- File storage abstraction
- Local storage implementation
- S3-compatible design or implementation
- Readiness checks
- Operational runbook

Acceptance criteria:

- Test file can be saved and retrieved, if storage is retained for future needs.
- Storage provider is configurable.
- Readiness detects dependency issues.

## 8. Definition of Done

Initial platform is complete when:

- Telegram webhook works over HTTPS.
- `/start`, `/help`, and `/weather` work.
- PostgreSQL persistence works for users and weather preferences.
- Weather forecasts are retrieved from the configured provider.
- Local development is documented.
- Deployment is documented.
- Secrets are not committed.
- Automated tests pass in CI.
- Required documentation exists under `docs/`.

## 9. Open Decisions

| Decision | Recommendation |
|---|---|
| Python bot framework | Direct Bot API client or thin framework wrapper |
| Backend framework | FastAPI |
| ORM | SQLAlchemy 2.x or SQLModel |
| Deployment mode | systemd first, containers later if needed |
| Weather provider | Configurable public API provider |
| File storage | Optional, local development, S3 production if needed later |
| Secrets | `.env` locally, managed secrets in production |
| Admin UI | Defer until MVP is stable |

## 10. AI Agent Instructions

When implementing this PRD:

- Generate small, testable modules.
- Do not mix Telegram transport code with business logic.
- Keep weather-provider integration isolated and configurable.
- Do not hardcode tokens, URLs, or credentials.
- Use environment configuration.
- Add tests with each major feature.
- Keep deployment files under `deploy/`.
- Keep documentation under `docs/`.
- Update this PRD when requirements change.

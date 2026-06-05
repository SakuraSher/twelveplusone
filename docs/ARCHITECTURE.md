# System Architecture

## Components
1. **API Gateway (Nginx)**: Terminates TLS (in prod), enforces security headers, rate limiting, and routes traffic.
2. **Auth Service**: Validates Okta JWKS, logs SSH/Okta logins. Owns `auth_db`.
3. **Dashboard Service**: Serves user-specific data. Owns `dashboard_db`.

## Security & Data Flow
1. User authenticates with Okta -> Receives JWT.
2. User sends JWT to API Gateway -> Proxied to Auth/Dashboard Service.
3. Service validates JWT signature against Okta's public JWKS (cached).
4. On success, a login event is written to `auth_db` (if applicable).
5. Request is processed; data is fetched from the service's isolated `*_db`.

## Production Readiness
- **Config**: Pydantic Settings (fails fast on missing env vars).
- **DB**: Alembic for versioned migrations.
- **Observability**: Structured JSON logging, `/health` endpoints.

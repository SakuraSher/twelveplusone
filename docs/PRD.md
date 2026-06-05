# Product Requirements Document (PRD): Secure Microservice Dashboard

## 1. Overview
A production-grade, microservices-based application providing individualized user dashboards. It enforces strict authentication via Okta (OIDC), supports SSH key-based access logging, and maintains strict data isolation via the Database-per-Service pattern.

## 2. User Stories
- **As a User**, I want to log in securely using my Okta credentials so that my identity is verified by our enterprise IDP.
- **As a DevOps Engineer**, I want every login attempt (Okta and SSH) immutably logged with IP and timestamp for security auditing.
- **As a System Admin**, I want the system to be observable via structured JSON logs and `/health` endpoints for Kubernetes readiness/liveness probes.

## 3. Functional Requirements
- **FR1**: System must validate Okta JWT tokens against the tenant's public JWKS.
- **FR2**: System must provide an endpoint to log SSH key fingerprint authentications.
- **FR3**: Auth Service must maintain its own PostgreSQL database for login logs.
- **FR4**: Dashboard Service must maintain its own PostgreSQL database for user-specific data.
- **FR5**: All database schema changes must be managed via Alembic migrations.

## 4. Non-Functional Requirements
- **NFR1**: Microservices must run as non-root users in Docker.
- **NFR2**: Local development must be orchestratable via `make up`.
- **NFR3**: CI/CD pipeline must enforce linting (Ruff) and >80% test coverage.
- **NFR4**: API Gateway must enforce security headers (HSTS, CSP, X-Frame-Options).

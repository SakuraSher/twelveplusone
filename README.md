# 🛡️ Secure Microservice Dashboard (Production Grade)

A production-ready, microservices-based application featuring Okta OIDC authentication, SSH login logging, isolated PostgreSQL databases, Alembic migrations, and comprehensive CI/CD scaffolding.

## 📁 Project Structure
- \`docs/\`: Product Requirements (PRD) and Architecture documents.
- \`auth-service/\`: Okta JWKS validation, SSH logging, isolated DB, Alembic.
- \`dashboard-service/\`: User-specific data serving, isolated DB, Alembic.
- \`.github/workflows/\`: CI pipeline for linting and testing.
- \`docker-compose.yml\`: Orchestrates services, databases, and API Gateway.
- \`nginx.conf\`: Hardened API Gateway with security headers and rate limiting.

## 🚀 Quick Start (Local Development)

1. **Prerequisites**: Docker, Docker Compose, and Make installed.
2. **Configure Environment**:
   \`\`\`bash
   cp .env.example .env
   # Edit .env with your actual Okta domain and credentials
   \`\`\`
3. **Start the Stack**:
   \`\`\`bash
   make up
   \`\`\`
4. **Run Database Migrations**:
   \`\`\`bash
   make migrate
   \`\`\`
5. **Run Unit Tests**:
   \`\`\`bash
   make test
   \`\`\`
6. **Lint & Format**:
   \`\`\`bash
   make lint
   make format
   \`\`\`

## 🔌 API Endpoints (via Gateway on port 8080)

- **Health Checks**: 
  - \`GET http://localhost:8080/health\` (Gateway)
  - \`GET http://localhost:8080/auth/health\` (Auth Service)
  - \`GET http://localhost:8080/dashboard/health\` (Dashboard Service)
- **Auth**:
  - \`POST http://localhost:8080/auth/login/ssh\` (Logs SSH fingerprint)
  - \`GET http://localhost:8080/auth/verify\` (Validates Okta JWT)
- **Dashboard**:
  - \`GET http://localhost:8080/dashboard/data\` (Fetches user config)
  - \`PUT http://localhost:8080/dashboard/config\` (Updates user config)

## 🏭 Production Deployment Checklist
- [ ] Update \`OKTA_DOMAIN\`, \`OKTA_ISSUER\`, and \`OKTA_AUDIENCE\` in \`.env\`.
- [ ] Change default PostgreSQL passwords in \`.env\` and \`docker-compose.yml\`.
- [ ] Configure Nginx for TLS/SSL termination (add \`listen 443 ssl\` and cert paths).
- [ ] Set up a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault) instead of \`.env\` files.
- [ ] Ensure \`LOG_LEVEL\` is set to \`INFO\` or \`WARNING\` in production.

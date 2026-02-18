# West Africa Airfare Watch

The **West Africa Airfare Watch** is a production-ready monorepo designed to track, score, and monitor airfare taxes and policy changes across West African countries.

## 🚀 Product Goals

1. **Public Site**: Display a counter of days since the reference announcement.
2. **Country Tracking**: Monitor measures reducing airfare taxes by country.
3. **Automated Pipeline**: Web and Social API scraping for automated monitoring.
4. **Trust Scoring**: Scoring system for data reliability.
5. **Admin Validation**: Interface for manual validation of scraped data.

## 🏗 Architecture

The project follows a microservices architecture within a monorepo structure.

```mermaid
graph TD
    User([User]) --> Web[Next.js Web App]
    Web --> API[FastAPI Backend]
    API --> DB[(PostgreSQL)]
    API --> Search[(Meilisearch)]
    Worker[Celery Worker] --> API
    Worker --> DB
    Worker --> Search
    Worker --> Social[Social/Web APIs]
    Broker[(Redis)] <--> Worker
    Broker <--> API
```

### Directory Structure

```
/apps
   /web         # Next.js Frontend (User & Admin)
   /api         # FastAPI Backend
   /worker      # Celery Worker for scraping/pipelines
/packages
   /shared-types # Shared Pydantic/TypeScript models
   /config       # Shared configuration constants
/docker          # Docker specific configurations
docker-compose.yml
Makefile
```

## 🛠 Tech Stack

- **Frontend**: Next.js 14, Tailwind CSS
- **Backend**: FastAPI, SQLModel (SQLAlchemy + Pydantic)
- **Worker**: Celery, Redis
- **Database**: PostgreSQL
- **Search**: Meilisearch
- **Infrastructure**: Docker, Docker Compose

## 🏁 Getting Started

### Prerequisites

- Docker & Docker Compose
- Make (optional, but recommended)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd west-africa-airfare-watch
   ```

2. **Environment Setup**
   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
   *Modify `.env` with real credentials if deploying.*

3. **Launch Development Environment**
   ```bash
   make dev
   ```
   This will build and start all services:
   - Web: http://localhost:3000
   - API: http://localhost:8000/docs
   - Meilisearch: http://localhost:7700

## 📦 Commands

| Command | Description |
|---------|-------------|
| `make dev` | Start all services in development mode |
| `make build` | Rebuild Docker images |
| `make migrate` | Run database migrations (Alembic) |
| `make seed` | Seed database with initial data |
| `make test` | Run Backend and Frontend tests |
| `make lint` | Run code linters (Flake8, ESLint) |

## 📝 Environment Variables

See `.env.example` for the full list of variables. Key variables include:
- `DATABASE_URL`: PostgreSQL connection string.
- `REDIS_URL`: Redis connection string.
- `MEILI_MASTER_KEY`: Meilisearch master key.

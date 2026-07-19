# Placewise

Placewise is a production-style AI-powered student placement management platform for colleges. It connects students, placement officers, and recruiters through secure role-based workflows, real-time notifications, resume intelligence, job matching, placement analytics, and recruitment automation.

## Stack

- Frontend: Next.js App Router, React, TypeScript, Tailwind CSS
- Backend: FastAPI, Motor/MongoDB, JWT authentication, WebSockets
- AI Layer: Python NLP and ML services for resume parsing, ATS scoring, job matching, placement prediction, career recommendations, and chatbot responses
- Deployment: Docker Compose with separate web, API, and Mongo services

## Workspace

```text
.
|-- apps/
|   `-- web/
|-- services/
|   `-- api/
|-- docker-compose.yml
`-- README.md
```

## Core Capabilities

### Student Portal

- JWT signup/login
- Profile builder for CGPA, skills, projects, certifications, and experience
- Resume upload with AI parsing
- ATS resume scoring against job descriptions
- AI job recommendations
- Placement readiness score
- Skill-gap recommendations and learning paths
- Application tracking
- Mock interview assistant

### Placement Officer Dashboard

- Student directory and lifecycle management
- Placement drive creation
- Eligibility filtering
- AI student shortlisting
- Analytics and placement metrics
- CSV/JSON report export hooks
- Notification center and live pipeline status

### Recruiter Portal

- Company registration and profile management
- Job posting
- Automatic eligible candidate discovery
- AI candidate ranking
- Interview scheduling
- Offer letter handling

### AI Services

- Resume parser with keyword and skill extraction
- Job matching engine using cosine similarity over structured skills
- Placement prediction model using weighted academic and interview features
- Career recommendation engine
- FAQ + context chatbot for placement queries

## Local Development

### 1. Web app

```bash
cd apps/web
npm install
npm run dev
```

### 2. API

```bash
cd services/api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Docker

```bash
docker compose up --build
```

## Environment

- Web: `apps/web/.env.local`
- API: `services/api/.env`

Example variables are included in the service directories.

## Architecture Notes

- MongoDB stores normalized documents across `users`, `students`, `recruiters`, `jobs`, `applications`, `interviews`, `placement_results`, `placement_drives`, and `notifications`.
- The API creates indexes at startup for common filters such as email, role, job status, recruiter ID, eligibility windows, and student readiness.
- The frontend is organized as SaaS dashboards with reusable cards, charts, and sidebar navigation.
- AI services are isolated under `services/api/app/ai` so they can later be swapped with external model providers or a dedicated ML service.

## Production Readiness Roadmap

- Add object storage for resume files
- Swap SMTP stub with SES/SendGrid
- Add audit logs and refresh tokens
- Add background workers for notifications and model retraining
- Add formal unit/integration tests and CI pipelines


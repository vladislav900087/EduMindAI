# EduMindAI

EduMindAI is an online learning platform for teachers and students. Teachers create and sell courses, lessons, quizzes, and assignments; students enroll or purchase courses, learn materials, complete tasks and track their progress.

## Main Features

1. JWT authentication and role-based access: student, teacher, and administrator.
2. Course creation, publishing, enrollment, and lesson progress tracking.
3. Quizzes, attempts, scoring, and AI-assisted quiz-question generation.
4. Assignments, submissions, grading, email notifications, and deadline reminders.
5. Mock wallet, course purchases, teacher earnings, and immutable transaction history.
6. Docker compose deployment with FastAPI, PostgreSQL, Redis, Celery worker, Celery Beat, and React.

## Technology Stack

1. Backend: FastAPI, Python
2. Database: PostgreSQL
3. ORM: SQLAlchemy
4. Migrations: Alembic
5. Background tasks: Celery, Redis
6. Frontend: React, TypeScript, Vite, Tailwind CSS
7. AI: Google Gemini API
8. Tests: Pytest
9. Deployment: Docker, Docker compose, Nginx

## Run With Docker

1. Copy 'env.example' to 'env'.
2. Fill in secure values for database credentials, 'SECRET KEY', SMTP settings and 'GEMINI_API_KEY'.
3. Start the application:


```bash
docker compose up -d --build
```

## Testing
```bash
docker compose --profile test rm -f postgres-test

docker compose --profile test run --rm pytest

docker compose --profile test stop postgres-test
```



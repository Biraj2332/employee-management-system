# Employee Management System (EMS)

Enterprise-grade Employee Management System.

**Stack**

- **Backend:** Django 5 + Django REST Framework, PostgreSQL, SimpleJWT (JWT + refresh), drf-spectacular (Swagger / OpenAPI), Celery-ready, pytest.
- **Frontend:** React 18 + Vite + TypeScript, Redux Toolkit + RTK Query, Material UI v5, React Router v6, React Hook Form + Zod.
- **Infra:** Docker + docker-compose (postgres, backend, frontend, nginx-ready), GitHub Actions CI.

> Note on ORM: The user requested "Prisma" with PostgreSQL. Prisma is not natively supported in the Django ecosystem (it's a Node.js-first ORM). The idiomatic, production-grade choice is **Django ORM**, which provides migrations, admin, model-level validation and tight DRF integration. This project uses Django ORM. If you specifically need Prisma, consider switching the backend to NestJS or Express.

---

## Features

- JWT authentication with refresh tokens and token rotation/blacklist.
- Role-Based Access Control: `ADMIN`, `HR`, `MANAGER`, `EMPLOYEE`.
- Employees: CRUD, profile, documents, search/filter/pagination.
- Departments & Designations.
- Attendance (check-in / check-out, daily logs).
- Leave management (request → approval workflow).
- Payroll (basic: salary structure, payslip generation per period).
- Performance reviews (periodic reviews with ratings & comments).
- Swagger / Redoc API docs.
- Seeded with Nepal-themed sample data (employees from Kavrepalanchok / Kathmandu, NPR salaries).
- Tests with pytest + factory-boy.
- Dockerized dev & prod-ready setup.
- GitHub Actions CI (lint + test).

---

## Quick start (Docker)

```bash
cp backend/.env.example backend/.env
docker compose up --build
```

Services:

| Service   | URL                              |
| --------- | -------------------------------- |
| Frontend  | http://localhost:5173            |
| Backend   | http://localhost:8000/api/v1/    |
| Swagger   | http://localhost:8000/api/docs/  |
| Redoc     | http://localhost:8000/api/redoc/ |
| Postgres  | localhost:5432                   |

Initial setup (run inside the backend container the first time):

```bash
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py seed
docker compose exec backend python manage.py createsuperuser
```

Default seeded admin:

- Email: `admin@ems.np`
- Password: `Admin@12345`

---

## Local (no Docker)

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Project layout

```
employee-management-system/
├── backend/
│   ├── config/                 # Django project (settings split base/dev/prod)
│   ├── apps/
│   │   ├── accounts/           # Custom User + JWT + RBAC
│   │   ├── common/             # Base models, permissions, pagination
│   │   ├── employees/
│   │   ├── departments/
│   │   ├── attendance/
│   │   ├── leaves/
│   │   ├── payroll/
│   │   └── performance/
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/                # store + RTK setup
│   │   ├── features/           # feature slices + pages (auth, employees, ...)
│   │   ├── components/
│   │   ├── layouts/
│   │   ├── routes/
│   │   └── theme/
│   ├── package.json
│   ├── vite.config.ts
│   └── Dockerfile
├── docker-compose.yml
├── .github/workflows/ci.yml
└── README.md
```

---

## RBAC matrix (summary)

| Resource       | ADMIN | HR  | MANAGER | EMPLOYEE |
| -------------- | :---: | :-: | :-----: | :------: |
| Users          |  CRUD |  R  |    -    |    -     |
| Employees      |  CRUD | CRUD|    R    |   R(self)|
| Departments    |  CRUD | CRUD|    R    |    R     |
| Attendance     |  R    |  R  |  R(team)|   CR(self)|
| Leaves         |  R/Approve | R/Approve | Approve(team) | CR(self) |
| Payroll        |  CRUD | CRUD|    -    |   R(self)|
| Performance    |  CRUD | CRUD|  CR(team)|  R(self)|

---

## License

MIT

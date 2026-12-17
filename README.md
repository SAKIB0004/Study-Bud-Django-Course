# StudyHub – Online Learning and Discussion Platform

**StudyBuddy** is a collaborative study-room application where users can create topic-based rooms, join discussions, exchange messages, and connect with other learners. It includes a separate administration area for managing users, rooms, and topics.

The project is built with a React frontend and a Django REST Framework backend. Django Channels and Redis provide real-time WebSocket notifications for administrators, while Oracle Database is used for persistent application data.

**Repository:** <https://github.com/SAKIB0004/studyhub-learning-platform>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Main Features](#main-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Running with Docker Compose](#running-with-docker-compose)
- [Useful Commands](#useful-commands)

---

## Project Overview

StudyBuddy helps learners study together through shared discussion rooms organized by topics. A registered user can create a room, choose its topics, participate in other rooms, and communicate with room members through messages.

The application also has a role-restricted administration panel. Root administrators can review application statistics and manage users, rooms, and topics. Administrative bulk-import tools support CSV and Excel files, and a WebSocket notification service informs connected administrators when a new user registers.

## Main Features

### User and Authentication

- User registration and login using email-based authentication.
- JWT access and refresh token authentication.
- Automatic access-token refresh in the frontend API client.
- Protected routes for authenticated users and guest-only routes for login and registration.
- User profiles with editable profile information, biography, and avatar.
- Role-based authorization for administrative access.

### Study Rooms and Discussions

- Create, update, and delete study rooms.
- Organize rooms using topics.
- View room details, room hosts, and participants.
- Join discussions and send messages inside rooms.
- Delete messages where permitted.
- Browse topics and view recent room activity.

### Administration Panel

- Dedicated Root Admin dashboard with user, room, and topic statistics.
- User management, including search, filtering, sorting, and account-status management.
- Room management, including room creation and room-message review.
- Topic management and topic browsing.
- Cursor-based pagination for administrative lists.
- Bulk import of users, rooms, and topics using **CSV** or **XLSX** files.
- Import validation with row-level error reporting. The current import parser accepts files up to 5 MB and up to 500 records per import.

### Real-Time Admin Notifications

- Django Channels and WebSockets deliver live notifications when a user registers.
- Redis is used as the Channels message broker.
- The notification WebSocket checks the JWT access token and allows only active Root Admin users to connect.

### Data and Performance

- Oracle Database integration through the Python `oracledb` driver.
- Django ORM models for users, roles, topics, rooms, and messages.
- Performance-testing resources are maintained under `performance_testing/`, including baseline and Locust-related work.

---

## Technology Stack

| Area | Technology | Version |
|---|---|---:|
| Backend | Python | 3.13 |
| Backend framework | Django | 6.1.2 |
| REST API | Django REST Framework | 3.18.3 |
| Authentication | Simple JWT | 5.5.1 |
| ASGI and WebSockets | Daphne, Django Channels | 4.2.3, 4.3.2 |
| Message broker | Redis, channels-redis | Redis 7, channels-redis 4.3.0 |
| Database | Oracle Database | External service |
| Oracle driver | python-oracledb | 26.2.0 |
| Frontend | React, React DOM | 19.3.1 |
| Frontend tooling | Create React App | 5.0.1 |
| Routing | React Router DOM | 7.18.5 |
| HTTP client | Axios | As specified in `frontend/package.json` |
| Spreadsheet support | openpyxl, ExcelJS, xlsx | See dependency files |
| Containerization | Docker Compose | Installed version |


---

## Project Structure

```text
Study-Bud-Django-Course/
│
├── .env.example                 # Example shared environment configuration
├── .gitignore
├── Dockerfile                   # Django/Daphne backend image
├── docker-compose.yml           # Backend and Redis services
│
├── backend/
│   ├── manage.py                # Django management commands
│   ├── requirements.txt         # Backend Python dependencies
│   ├── show_urls.py             # Utility for listing registered URL routes
│   │
│   ├── studybud/                 # Django project configuration
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py               # HTTP and WebSocket application routing
│   │   └── wsgi.py
│   │
│   └── base/                     # Main application
│       ├── models.py             # User, Role, Topic, Room, and Message models
│       ├── views.py              # Server-rendered views and application logic
│       ├── urls.py
│       ├── signals.py            # New-user registration signal
│       ├── api/
│       │   ├── views.py          # REST API views
│       │   ├── serializers.py
│       │   └── admin/
│       │       ├── views.py      # Administrative API endpoints
│       │       ├── serializers.py
│       │       ├── permissions.py
│       │       ├── pagination.py
│       │       └── bulk_import/  # Shared CSV/XLSX import utilities
│       ├── websocket/
│       │   ├── consumers.py
│       │   ├── routing.py
│       │   └── notifications/
│       └── migrations/
│
├── frontend/
│   ├── public/
│   ├── package.json
│   ├── package-lock.json
│   └── src/
│       ├── App.js
│       ├── index.js
│       ├── assets/styles/        # Application and admin styling
│       ├── components/           # Reusable UI components
│       │   ├── activities/
│       │   ├── admin/
│       │   ├── common/
│       │   ├── layout/
│       │   ├── profile/
│       │   ├── rooms/
│       │   └── topics/
│       ├── context/              # Authentication context
│       ├── hooks/                # Shared React hooks
│       ├── layouts/              # Main and admin layouts
│       ├── pages/                # User-facing pages
│       │   └── admin/            # Admin dashboard and management pages
│       ├── routes/               # Public, guest, protected, and admin routes
│       ├── services/
│       │   ├── api/              # Axios instance and API service modules
│       │   └── storage/          # Token storage
│       └── utils/
│
└── performance_testing/
    ├── baseline/
    └── locust/
```

---

## Requirements

Install the following before setting up the project:

- Python 3.13
- Node.js and npm (use a version compatible with Create React App 5)
- Docker Desktop with Docker Compose
- Access to an Oracle Database instance
- Git

The standard local-development setup runs the React frontend and Django backend directly on Windows. Redis runs in Docker, and the backend connects to the configured Oracle Database instance.

## Getting Started

The following steps use Windows PowerShell. The recommended local setup runs Django and React on Windows, Redis in Docker, and connects to an available Oracle Database.

### 1. Clone the repository

```powershell
git clone https://github.com/SAKIB0004/Study-Bud-Django-Course.git
cd Study-Bud-Django-Course
```

### 2. Configure the environment

Create the root `.env` file:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your Oracle credentials, Django secret, JWT secrets, and local service settings. At minimum, configure the database and the following local-development values:

```env
ORACLE_DB_NAME=your_service_name
ORACLE_DB_USER=your_database_user
ORACLE_DB_PASSWORD=your_database_password
ORACLE_DB_HOST=127.0.0.1
ORACLE_DB_PORT=1521

DJANGO_SECRET_KEY=your_django_secret
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

REDIS_HOST=127.0.0.1
REDIS_PORT=6379

CORS_ALLOWED_ORIGINS=http://localhost:5001,http://127.0.0.1:5001
PORT=5001
REACT_APP_API_URL=http://127.0.0.1:8000/api

SPRING_JWT_SECRET=your_secret
JWT_SECRET=your_secret
DJANGO_JWT_SECRET=your_secret
ADMIN_DEFAULT_USER_PASSWORD=your_admin_password
```

Django reads the root `.env` file through its settings configuration. The frontend must also be configured to load this shared file before `npm start` or `npm run build`; follow the frontend environment-loading setup maintained in the project configuration.

### 3. Set up the backend

From the repository root, create and activate a virtual environment, then install the dependencies:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r .\backend\requirements.txt
```

Make sure Oracle is running and the database settings in `.env` are correct. Then run the migrations:

```powershell
cd backend
python manage.py migrate
```

### 4. Start Redis

In a separate PowerShell terminal at the repository root, start Redis:

```powershell
docker compose up -d redis
```

Check that it is ready:

```powershell
docker exec studybud-redis redis-cli ping
```

The expected response is `PONG`.

### 5. Run the backend

From the `backend` directory, start Daphne:

```powershell
python -m daphne -b 127.0.0.1 -p 8000 studybud.asgi:application
```

Daphne serves both the Django API and WebSocket connections. Keep this terminal running.

### 6. Run the frontend

Open another PowerShell terminal, go to the frontend directory, install dependencies, and start React:

```powershell
cd frontend
npm install
npm start
```

The frontend runs at `http://localhost:5001`.

For local development, the services run as follows:

| Service | Runtime |
|---|---|
| React frontend | Windows / Node.js |
| Django API and WebSockets | Windows / Python (Daphne) |
| Redis | Docker container |
| Oracle Database | Configured database host |

---

## Running with Docker Compose

Docker Compose can run the Django/Daphne backend and Redis in containers. Configure the root `.env` first, then run these commands from the repository root:

```powershell
docker compose up --build -d
docker compose logs -f backend
docker compose down
```

The Compose setup does not containerize the React frontend. Check the Oracle host and other Docker-specific settings in `docker-compose.yml` before starting the containers. Do not run the containerized backend and the local Daphne server simultaneously on the same port.

---

## Useful Commands

### Backend

Run from the `backend` directory with the virtual environment activated:

```powershell
python manage.py check
python manage.py migrate
python show_urls.py
```

### Frontend

Run from the `frontend` directory:

```powershell
npm start       # Start the development server
npm test        # Run the test suite
npm run build   # Create an optimized production build
```

---

## License and Acknowledgements

This project builds on the Django and React ecosystems. See the repository for the source code and project history.

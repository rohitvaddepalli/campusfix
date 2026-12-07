# CampusFix

CampusFix is a full-stack campus issue and complaint management application built with **Django REST Framework** (backend) and **React + Vite** (frontend).

## Tech Stack

- **Backend:** Python, Django 5.2, Django REST Framework, `django-cors-headers`, SQLite
- **Frontend:** React 19, Vite 8, ESLint

## Project Structure

```text
CampusFix/
├── backend/
│   ├── complaints/        # Complaint model, serializer, views, and URLs
│   ├── config/            # Django settings, root URLs, ASGI/WSGI
│   ├── departments/       # Department model and admin config
│   ├── users/             # Users app
│   └── manage.py
├── frontend/
│   ├── public/            # Static public assets
│   ├── src/               # React source files
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── docs/                  # Project documentation
└── .gitignore
```

## Features & Data Models

### Complaints (`backend/complaints`)
The `Complaint` model tracks campus issues with:
- **Categories:** `ELECTRICAL`, `INTERNET`, `CLASSROOM`, `LAB`, `HOSTEL`, `OTHER` (default)
- **Priorities:** `LOW`, `MEDIUM` (default), `HIGH`
- **Statuses:** `OPEN` (default), `IN_PROGRESS`, `RESOLVED`, `CLOSED`
- **Relations:** `created_by` (User), `assigned_to` (User, optional), `department` (`Department`, optional)

### Departments (`backend/departments`)
The `Department` model stores campus departments (`name`, `description`, `created_at`) that complaints can be associated with.

## API Endpoints

| Method | Endpoint | Description | Auth |
| --- | --- | --- | --- |
| `GET` | `/api/complaints/` | List complaints created by the authenticated user | Required |
| `POST` | `/api/complaints/` | Create a new complaint (`title`, `description`, `category`, `location`) | Required |
| — | `/api-auth/` | DRF browsable API login/logout | — |
| — | `/admin/` | Django Admin interface | Staff/Admin |

> **Note:** `ComplaintDetailView` (`RetrieveUpdateDestroyAPIView`) is implemented in `backend/complaints/views.py` and ready to be wired into `backend/complaints/urls.py`.

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm

### 1. Backend Setup

```powershell
cd backend

# Create and activate a virtual environment (if not already present)
python -m venv venv
venv\Scripts\Activate

# Install dependencies
pip install django djangorestframework django-cors-headers

# Apply database migrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

The backend API runs at `http://127.0.0.1:8000/`.

### 2. Frontend Setup

```powershell
cd frontend

# Install dependencies
npm install

# Start the Vite development server
npm run dev
```

The frontend runs at `http://localhost:5173/` (already allowed in `CORS_ALLOWED_ORIGINS` in `backend/config/settings.py`).

### Frontend Scripts

| Command | Description |
| --- | --- |
| `npm run dev` | Start Vite development server |
| `npm run build` | Build production bundle |
| `npm run lint` | Run ESLint |
| `npm run preview` | Preview production build |

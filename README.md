# CRM Enterprise Application

A modern, full-stack Customer Relationship Management (CRM) platform built with a **Python Django REST Framework** backend, **PostgreSQL** database, and **React (Vite)** frontend.

---

## Architecture & Features

### Tech Stack
- **Backend**: Python 3.12, Django 6.1, Django REST Framework, SimpleJWT (JWT Auth), ReportLab (PDF Quotation Generation), psycopg2-binary, django-cors-headers.
- **Frontend**: React 18, Vite, React Router DOM, Axios (with JWT interceptors), Lucide Icons, Vanilla CSS Design System.
- **Database**: PostgreSQL 17 (`crm_db`).

### Modules Included
1. **Admin Dashboard**: Real-time KPI stats (Leads, Revenue, Conversion rate, Pipeline breakdown).
2. **Lead Management**: Lead tracking, status, priority, and 1-click **Convert to Customer** feature.
3. **Customer Directory**: Centralized profile and account records.
4. **Sales & Opportunity Pipeline**: Multi-stage deal tracking with win probabilities.
5. **Follow-up & Activity Scheduler**: Phone call, meeting, and email activity tracking.
6. **Commercial Quotations**: Itemized quotes, GST tax calculation, and **1-click ReportLab PDF Export**.
7. **Product & Service Catalog**: SKU management, pricing, and GST tax percentage configuration.
8. **Employee & Role Management**: Access roles (`ADMIN`, `SALES_EMPLOYEE`, `MANAGER`).
9. **Task Management**: Task creation, priority tagging, and due dates.
10. **Reports & Analytics**: Aggregated metrics and summary API.

---

## Local Setup & Quickstart Guide

### Prerequisites
- **Node.js**: v18+ (Tested on v22.18.0)
- **Python**: v3.10+ (Tested on v3.12)
- **PostgreSQL**: v14+ (Tested on PostgreSQL 17 running on port 5432)

---

### 1. Database Setup (PostgreSQL)

Ensure PostgreSQL is running locally on port 5432. Connect using `psql` and create the `crm_db` database:

```sql
CREATE DATABASE crm_db;
```

---

### 2. Backend Setup (Django REST API)

1. Navigate to project root:
   ```bash
   cd c:\Users\DELL\Documents\GitHub\CRM
   ```

2. Create and activate a Python virtual environment:
   ```bash
   py -3.12 -m venv venv
   .\venv\Scripts\activate
   ```

3. Install backend dependencies:
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt psycopg2-binary python-dotenv django-cors-headers reportlab
   ```

4. Create `.env` in the `backend/` folder:
   ```env
   DEBUG=True
   SECRET_KEY=django-insecure-crm-super-secret-key-change-me!
   ALLOWED_HOSTS=localhost,127.0.0.1
   DB_ENGINE=django.db.backends.postgresql
   DB_NAME=crm_db
   DB_USER=postgres
   DB_PASSWORD=postgres
   DB_HOST=127.0.0.1
   DB_PORT=5432
   CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
   ```

5. Run database migrations:
   ```bash
   cd backend
   ..\venv\Scripts\python.exe manage.py makemigrations employees leads customers sales followups products quotations tasks reports
   ..\venv\Scripts\python.exe manage.py migrate
   ```

6. Seed initial demonstration data (Creates admin superuser & sales representative accounts):
   ```bash
   ..\venv\Scripts\python.exe manage.py seed_data
   ```

7. Start Django REST API server:
   ```bash
   ..\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
   ```
   > Backend API server will run at: `http://127.0.0.1:8000/api/`

---

### 3. Frontend Setup (React + Vite)

1. Open a new terminal window and navigate to `frontend`:
   ```bash
   cd c:\Users\DELL\Documents\GitHub\CRM\frontend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

3. Start Vite dev server:
   ```bash
   npm run dev
   ```
   > Frontend web app will run at: `http://localhost:5173/`

---

## Demo Login Credentials

| Role | Username | Password | Permissions |
| :--- | :--- | :--- | :--- |
| **System Administrator** | `admin` | `admin123` | Full access (Users, Reports, System Settings) |
| **Sales Employee** | `sales_alex` | `sales123` | Assigned Leads, Sales Pipeline, Follow-ups, Quotations |

---

## API Endpoints Summary

- `POST /api/auth/token/` - Obtain JWT Access & Refresh Token
- `GET /api/employees/me/` - Fetch authenticated user profile
- `GET/POST /api/leads/` - Lead CRUD
- `POST /api/leads/{id}/convert/` - Convert Lead to Customer
- `GET/POST /api/customers/` - Customer Account management
- `GET/POST /api/sales/` - Sales Opportunity & Pipeline stages
- `GET/POST /api/quotations/` - Commercial Quotation builder
- `GET /api/quotations/{id}/pdf/` - Download PDF Commercial Quotation
- `GET /api/reports/dashboard/` - Real-time aggregated dashboard summary metrics
"# PL-CRM" 

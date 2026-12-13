# Event Ticket Booking System

A full-stack **Event Ticket Booking System** built with **FastAPI**, **SQLAlchemy**, **SQLite**, **React**, and **Tailwind CSS**, developed following **Test-Driven Development (TDD)** principles and clean REST API design.

---

## Table of Contents
1. [Features](#features)
2. [Tech Stack](#tech-stack)
3. [Project Structure](#project-structure)
4. [Database Schema](#database-schema)
5. [API Endpoints](#api-endpoints)
6. [Local Setup & Running the Project](#local-setup--running-the-project)
7. [Test Report](#test-report)
8. [Screenshots](#screenshots)
9. [My AI Usage](#my-ai-usage)

---

## Features
- **Authentication & Role-Based Access Control (RBAC):** User registration and JWT-based login supporting `user` and `admin` roles.
- **Admin Event Management:** Create, update, and delete events, enforce unique `event_code` identifiers, and add extra seats to existing events.
- **Event Discovery & Multi-Field Search:** Browse upcoming events (automatically filtering out past events) and search/filter by event name, venue, category, date range, and maximum price.
- **Ticket Booking & Cancellation:** Book tickets with atomic seat deduction, block bookings for past or sold-out events, view personal booking history, and cancel upcoming bookings to automatically restore seats.

---

## Tech Stack
- **Backend:** Python 3.12, FastAPI, SQLAlchemy, SQLite, Pytest, `python-jose` (JWT), `passlib[bcrypt]`
- **Frontend:** React (Vite), Tailwind CSS v4, Axios, React Router

---

## Project Structure

```text
event-ticket-booking-system/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── auth.py          # Registration & JWT login routes
│   │   │   ├── events.py        # Event CRUD, upcoming list & search filters
│   │   │   └── bookings.py      # Ticket booking, add-seats & cancellation routes
│   │   ├── auth.py              # Password hashing, JWT helpers & role dependencies
│   │   ├── database.py          # SQLite engine & SQLAlchemy session setup
│   │   ├── main.py              # FastAPI app initialization & CORS middleware
│   │   ├── models.py            # SQLAlchemy ORM models (User, Event, Booking)
│   │   └── schemas.py           # Pydantic request/response validation schemas
│   ├── tests/
│   │   ├── conftest.py          # Isolated SQLite test DB & FastAPI TestClient fixtures
│   │   ├── test_events.py       # Event CRUD, RBAC & search filter unit/integration tests
│   │   └── test_bookings.py     # Booking, seat deduction, past-event & cancellation tests
│   ├── pytest.ini
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── AuthPage.jsx     # Login & Sign Up (User/Admin role selection)
│   │   │   ├── Dashboard.jsx    # Upcoming events grid, search filters & booking flow
│   │   │   ├── MyBookings.jsx   # Personal booking history & ticket cancellation
│   │   │   └── AdminPanel.jsx   # Admin event create/edit/delete & add-seats manager
│   │   ├── api.js               # Axios instance with JWT Authorization interceptor
│   │   ├── App.jsx              # Navigation bar & role-protected routing
│   │   ├── index.css            # Tailwind CSS import
│   │   └── main.jsx             # React entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── prompts/
│   └── gemini-chat.md           # Complete, unedited AI prompt & response logs
├── screenshots/
│   ├── login.png
│   ├── dashboard.png
│   ├── bookings.png
│   └── admin.png
├── .gitignore
└── README.md
```

---

## Database Schema

- **`users`:** `id` (PK), `email` (Unique), `hashed_password`, `role` (`user` | `admin`)
- **`events`:** `id` (PK), `event_code` (Unique), `name`, `venue`, `category`, `date_time`, `ticket_price`, `seats_available`
- **`bookings`:** `id` (PK), `user_id` (FK → `users.id`), `event_id` (FK → `events.id`), `tickets`, `total_price`, `booked_at`, `status` (`confirmed` | `cancelled`)

---

## API Endpoints

### Authentication
| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/register` | Public | Register a new `user` or `admin` account |
| `POST` | `/api/auth/login` | Public | Authenticate user and return JWT bearer token |

### Events
| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/events` | Authenticated | List all upcoming events (`date_time > now`) |
| `GET` | `/api/events/search` | Authenticated | Filter events by `name`, `venue`, `category`, `start_date`, `end_date`, `max_price` |
| `POST` | `/api/events` | Admin only | Create a new event (enforces unique `event_code`) |
| `PUT` | `/api/events/{id}` | Admin only | Update an existing event |
| `DELETE` | `/api/events/{id}` | Admin only | Delete an event |
| `POST` | `/api/events/{id}/add-seats` | Admin only | Add additional seats to an event |

### Bookings
| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/events/{id}/book` | Authenticated | Book tickets for an upcoming event and deduct available seats |
| `GET` | `/api/bookings/me` | Authenticated | Retrieve the logged-in user's booking history |
| `POST` | `/api/bookings/{id}/cancel` | Owner only | Cancel an upcoming booking and restore seats to the event |

---

## Local Setup & Running the Project

### 1. Backend Setup
```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```
- **Backend API:** `http://127.0.0.1:8000`
- **Interactive Swagger Docs:** `http://127.0.0.1:8000/docs`

### 2. Frontend Setup
Open a second terminal in the project root:
```bash
cd frontend
npm install
npm run dev
```
- **Frontend Application:** `http://localhost:5173`

---

## Test Report

Run the automated backend test suite from the `backend/` directory:
```bash
python -m pytest -v
```

| Test Suite | Tests | Status | Covered Scenarios |
| :--- | :---: | :---: | :--- |
| `tests/test_events.py` | 6 | Passed | Admin creation, non-admin `403` restriction, duplicate `event_code` rejection, upcoming-only filtering, multi-field search, update/delete |
| `tests/test_bookings.py` | 6 | Passed | Ticket booking & seat deduction, over-capacity/zero ticket validation, past-event rejection, admin `add-seats`, user-scoped booking history, cancellation & seat restoration |
| **Total** | **12** | **12 Passed, 0 Failed** | Full business-rule, edge-case, and RBAC verification |

---

## Screenshots

### 1. Login & Registration
![Login Screen](screenshots/login.png)

### 2. Upcoming Events & Search Filters
![Events Dashboard](screenshots/dashboard.png)

### 3. My Bookings & Ticket Cancellation
![My Bookings](screenshots/bookings.png)

### 4. Admin Event & Seat Manager
![Admin Panel](screenshots/admin.png)

---

## My AI Usage
- **AI Tool Used:** Google Gemini
- **Unedited Prompt Logs:** Full raw conversation logs are stored in [`prompts/gemini-chat.md`](prompts/gemini-chat.md).
- **How I Used It:**
  - **Architecture & Data Modeling:** Planned the relational schema (`User`, `Event`, `Booking`) and REST API endpoints with role-based permissions.
  - **Test-Driven Development (Red-Green Workflow):** Generated initial `pytest` test suites (`test_events.py` and `test_bookings.py`) before implementing FastAPI routes to verify business rules and edge cases first.
  - **Debugging & Environment Configuration:** Resolved Python relative import paths, Windows PowerShell multi-line Git commit formatting, and Vite + Tailwind CSS v4 setup issues.
  - **Frontend Implementation:** Scaffolded the React components (`AuthPage`, `Dashboard`, `MyBookings`, `AdminPanel`) and Axios request interceptor for automatic JWT header injection.
- **Reflection:** Using Gemini significantly reduced repetitive boilerplate setup and surfaced subtle edge cases early—such as timezone-naive vs. timezone-aware datetime comparisons, preventing duplicate cancellations, and enforcing role checks across both API endpoints and UI routes—allowing me to focus on verifying business logic end-to-end.
Event Booking Guide
https://gemini.google.com/app/e080dc38e5f04923
User prompt: can u help creatig this project step by step and also steps for uploading on github as said
Response: Here is a complete, step-by-step roadmap to build the Event Ticket Booking System while strictly following Incubyte’s evaluation rules (TDD commit history, AI co-authorship, and unedited AI prompt logs).
1. Recommended Tech Stack & Folder Structure
Since the assessment allows Python, Node.js, or Ruby for the backend and requires React + Tailwind for the frontend, this stack is the cleanest and fastest to test:
• Backend: Python with FastAPI + SQLAlchemy + SQLite (persisted to a .db file, not in-memory) + Pytest
• Auth: JWT (python-jose / PyJWT) + password hashing (passlib[bcrypt])
• Frontend: React (via Vite) + Tailwind CSS + Axios + React Router
Create a single root folder with this structure:
event-ticket-booking-system/
├── backend/
│ ├── app/
│ │ ├── main.py
│ │ ├── database.py
│ │ ├── models.py
│ │ ├── schemas.py
│ │ ├── auth.py
│ │ └── routers/
│ ├── tests/
│ └── requirements.txt
├── frontend/
│ ├── src/
│ └── package.json
├── prompts/ <-- Mandatory: raw, unedited AI chat logs
└── README.md <-- Mandatory: setup, screenshots, test report, "My AI Usage"
```[cite: 1, 2, 3]
---
## 2. Step-by-Step Build Plan (TDD Workflow)
Incubyte specifically checks your Git history for a **Red → Green → Refactor** pattern[cite: 2]. For every feature below, follow this exact loop:
1. **Red:** Write a failing test first and commit (`test: add failing test for ...`).
2. **Green:** Write the minimum code to make the test pass and commit (`feat: implement ...`).
3. **Refactor:** Clean up the code while keeping tests green and commit (`refactor: clean up ...`)[cite: 2, 3].
### Phase 1: Project Initialization & Database Setup
1. Initialize a brand-new Git repository (do not reuse any old repo)[cite: 4].
2. Set up the Python virtual environment inside `backend/`, install `fastapi`, `uvicorn`, `sqlalchemy`, `pytest`, `httpx`, `passlib[bcrypt]`, and `python-jose`.
3. Configure SQLite in `database.py` (using a local file like `sqlite:///./events.db`) and define the 3 core tables in `models.py`:
* **User:** `id`, `email`, `hashed_password`, `role` (`user` or `admin`).
* **Event:** `id`, `event_code` (unique), `name`, `venue`, `category`, `date_time`, `ticket_price`, `seats_available`.
* **Booking:** `id`, `user_id`, `event_id`, `tickets`, `total_price`, `booked_at`, `status` (`confirmed` or `cancelled`)[cite: 1, 2].
### Phase 2: User Authentication (TDD)
1. Write tests for `POST /api/auth/register` (new user, duplicate email rejection) and `POST /api/auth/login` (valid credentials returning JWT, invalid credentials returning 401).
2. Implement password hashing, JWT token generation, and FastAPI dependencies (`get_current_user` and `require_admin`)[cite: 1].
### Phase 3: Events API (TDD)
1. Write tests and implement the protected Event endpoints:
* `POST /api/events` (Admin only; reject duplicate `event_code`).
* `GET /api/events` (List all upcoming events).
* `GET /api/events/search` (Filter by `name`, `venue`, `category`, `start_date`/`end_date`, `min_price`/`max_price`).
* `PUT /api/events/:id` (Admin only; reject duplicate `event_code`).
* `DELETE /api/events/:id` (Admin only)[cite: 1, 2].
### Phase 4: Bookings & Business Rules (TDD)
1. Write tests and implement the Booking endpoints, covering every edge case:
* `POST /api/events/:id/book`: Validate `tickets >= 1` (whole number), `tickets <= seats_available`, and event date is in the future. Deduct `seats_available` and save `total_price = ticket_price * tickets`.
* `POST /api/events/:id/add-seats`: Admin only; increase `seats_available`.
* `GET /api/bookings/me`: Return only the logged-in user's bookings.
* `POST /api/bookings/:id/cancel`: Allow only the booking owner, only before the event starts, prevent double cancellation, mark status as `cancelled`, and return tickets to `seats_available`[cite: 1, 2].
### Phase 5: React + Tailwind Frontend
1. Scaffold the frontend inside `frontend/` using Vite (`npm create vite@latest . -- --template react`) and install Tailwind CSS.
2. Build the core pages and components:
* **Login & Register** pages (storing JWT in `localStorage` and attaching it to API requests).
* **Events Dashboard:** Displays upcoming events, search/filter bar, and a **Book** button (with ticket quantity selector) that disables automatically if sold out or already started.
* **My Bookings Page:** Lists user bookings with a **Cancel** button on active, upcoming bookings.
* **Admin Panel:** Forms to create, edit, delete events, and add seats[cite: 2].
### Phase 6: Documentation, Screenshots & AI Logs
1. Run `pytest -v` and save the terminal output/test report for your `README.md`.
2. Take screenshots of your working app (Login, Dashboard, Booking modal, My Bookings, Admin panel).
3. Export this entire AI chat (and any other AI sessions you use) **raw and unedited** into the `prompts/` folder (e.g., `prompts/gemini-session-1.txt` or `.md`). Do not summarize or edit the chat logs[cite: 3, 4].
4. Write a thorough `README.md` with project overview, local setup steps, screenshots, test report, and the mandatory **"My AI Usage"** section[cite: 3].
---
## 3. How to Commit (With AI Co-Authorship) & Upload to GitHub
### Step A: Initialize Git Locally
Run these commands in your project root folder:
```bash
git init
git branch -M main
Step B: Committing with Mandatory AI Co-Authorship
Whenever you use AI for code, tests, or debugging, leave two blank lines before the Co-authored-by line:
git add .
git commit -m "feat: implement event booking endpoint
Used Gemini to scaffold the booking route and validation logic, then verified edge cases with pytest.
Co-authored-by: Gemini <gemini@users.noreply.github.com>"
```[cite: 3]
### Step C: Option 1 — Upload to a Public GitHub Repository
1. Go to GitHub and click **New repository**.
2. Name it (e.g., `event-ticket-booking-system`), set it to **Public**, and **do not** initialize with a README or `.gitignore` (you already have them locally).
3. Link and push your local repo:
```bash
git remote add origin https://github.com/<your-username>/event-ticket-booking-system.git
git push -u origin main
4. Share the public repository URL as your submission.
Step D: Option 2 — Submit as a Git Bundle (If Keeping Private)
If you prefer not to make your repo public, commit all your work and run these commands from the project root:
git bundle create <your-full-name>.bundle --all
git bundle verify <your-full-name>.bundle
Once it confirms the bundle is okay, upload the .bundle file to the assessment submission link.
Would you like to start Phase 1 right now with the exact folder setup, requirements.txt, database.py, and models.py?
User prompt: yes go ahead and give me setup and then code by filename
Response: Here is Phase 1: Project Initialization, Database, and Core Models.
1. Terminal Setup
Open your terminal (PowerShell or Command Prompt) in the folder where you want to create the project and run:
mkdir event-ticket-booking-system
cd event-ticket-booking-system
# Initialize a fresh Git repository
git init
git branch -M main
# Create folder structure
mkdir -p backend/app/routers backend/tests prompts
Now set up the Python virtual environment inside backend:
cd backend
python -m venv venv
# Activate on Windows (PowerShell/CMD):
venv\Scripts\activate
# (On Mac/Linux, use: source venv/bin/activate)
2. Code by Filename
.gitignore (at project root)
# Python
backend/venv/
__pycache__/
*.pyc
*.db
# Frontend (for later)
frontend/node_modules/
frontend/dist/
# Environment & IDE
.env
.vscode/
.idea/
backend/requirements.txt
fastapi==0.115.0
uvicorn==0.30.6


sqlalchemy==2.0.35
pydantic[email]==2.9.2
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
bcrypt==4.0.1
pytest==8.3.3
httpx==0.27.2
Install the dependencies now:
pip install -r requirements.txt
backend/app/__init__.py
Create an empty file at backend/app/__init__.py (and another empty file at backend/app/routers/__init__.py) so Python treats them as packages.
backend/app/database.py
Uses a persistent local SQLite file (events.db) as required.
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
DATABASE_URL = "sqlite:///./events.db"
engine = create_engine(
DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
def get_db():
db = SessionLocal()
try:
yield db
finally:
db.close()
backend/app/models.py
Defines the User, Event, and Booking tables matching all business rules.
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
class User(Base):
__tablename__ = "users"
id = Column(Integer, primary_key=True, index=True)
email = Column(String, unique=True, index=True, nullable=False)
hashed_password = Column(String, nullable=False)
role = Column(String, default="user", nullable=False) # "user" or "admin"
bookings = relationship("Booking", back_populates="user")
class Event(Base):
__tablename__ = "events"
id = Column(Integer, primary_key=True, index=True)
event_code = Column(String, unique=True, index=True, nullable=False)
name = Column(String, nullable=False)
venue = Column(String, nullable=False)
category = Column(String, nullable=False)
date_time = Column(DateTime, nullable=False)
ticket_price = Column(Float, nullable=False)
seats_available = Column(Integer, nullable=False)
bookings = relationship("Booking", back_populates="event", cascade="all, delete-orphan")
class Booking(Base):
__tablename__ = "bookings"
id = Column(Integer, primary_key=True, index=True)
user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
tickets = Column(Integer, nullable=False)
total_price = Column(Float, nullable=False)
booked_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
status = Column(String, default="confirmed", nullable=False) # "confirmed" or "cancelled"
user = relationship("User", back_populates="bookings")
event = relationship("Event", back_populates="bookings")
backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
# Create database tables on startup
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Event Ticket Booking System")
# Allow React frontend (Vite default port 5173) to call the API
app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
@app.get("/health")
def health_check():
return {"status": "ok"}
3. Verify & Make Your First Commit
From inside the backend/ folder, start the server:
uvicorn app.main:app --reload
Open [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) in your browser. You should see {"status":"ok"} and an events.db file created inside backend/. Stop the server with Ctrl + C.
Now go back to the project root (cd ..) and make your first commit with the mandatory AI co-author trailer:
git add .
git commit -m "chore: initialize FastAPI project with SQLite database and models
Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models.
Co-authored-by: Gemini <gemini@users.noreply.github.com>"
User prompt: git commit -m "chore: initialize FastAPI project with SQLite database and models Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models. Co-authored-by: Gemini <gemini@users.noreply.github.com>"
Response: If you pasted that here by mistake—no worries! Run it in your terminal. (Quick Windows tip: if a multi-line git commit -m "..." gives you trouble in Command Prompt, you can pass multiple -m flags instead: git commit -m "chore: ..." -m "Used Gemini..." -m "" -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>".)
Now let's move to Phase 2: User Authentication (Register & Login with JWT) using strict Red → Green TDD.
Step 1 (RED): Write Failing Tests First
backend/tests/conftest.py
Sets up a separate test SQLite database (test_events.db) that resets cleanly for every test so your main events.db stays untouched.
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
TEST_DATABASE_URL = "sqlite:///./test_events.db"
engine = create_engine(
TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
@pytest.fixture(scope="function")
def db_session():
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
db = TestingSessionLocal()
try:
yield db
finally:
db.close()
@pytest.fixture(scope="function")
def client(db_session):
def override_get_db():
try:
yield db_session
finally:
pass
app.dependency_overrides[get_db] = override_get_db
   
2 of 26 13-12-2026, 19:50
with TestClient(app) as c:
yield c
app.dependency_overrides.clear()
backend/tests/test_auth.py
def test_register_user_success(client):
response = client.post(
"/api/auth/register",
json={"email": "user@example.com", "password": "strongpassword123"},
)
assert response.status_code == 201
data = response.json()
assert data["email"] == "user@example.com"
assert data["role"] == "user"
assert "id" in data
assert "password" not in data
def test_register_duplicate_email_fails(client):
client.post(
"/api/auth/register",
json={"email": "dup@example.com", "password": "password123"},
)
response = client.post(
"/api/auth/register",
json={"email": "dup@example.com", "password": "password456"},
)
assert response.status_code == 400
assert "already registered" in response.json()["detail"].lower()
def test_login_success_returns_jwt(client):
client.post(
"/api/auth/register",
json={"email": "login@example.com", "password": "mypassword"},
)
response = client.post(
"/api/auth/login",
json={"email": "login@example.com", "password": "mypassword"},
)
assert response.status_code == 200
data = response.json()
assert "access_token" in data
assert data["token_type"] == "bearer"
def test_login_wrong_password_fails(client):
client.post(
"/api/auth/register",
json={"email": "wrong@example.com", "password": "correctpassword"},
)
response = client.post(
"/api/auth/login",
json={"email": "wrong@example.com", "password": "badpassword"},
)
assert response.status_code == 401
Run Pytest (Confirm RED) & Commit
From inside backend/:
pytest -v
All 4 tests should fail (404 Not Found). Now commit this Red step from the project root:
git add .
git commit -m "test: add failing tests for user registration and login" -m "Used Gemini to draft pytest fixtures and auth test cases following TDD." -m "" -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>"
Step 2 (GREEN): Implement Auth to Pass the Tests
backend/app/schemas.py
from pydantic import BaseModel, EmailStr, Field
class UserCreate(BaseModel):
email: EmailStr
password: str = Field(..., min_length=6)
role: str = "user" # "user" or "admin"
class UserLogin(BaseModel):
email: EmailStr
password: str
class UserResponse(BaseModel):
id: int
email: EmailStr
role: str
model_config = {"from_attributes": True}
class Token(BaseModel):
access_token: str
token_type: str
role: str
email: EmailStr
backend/app/auth.py
Handles password hashing, JWT creation/verification, and route protection dependencies (get_current_user and require_admin).
import os
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from .database import get_db
from .models import User
SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-dev-key-change-in-prod")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 # 24 hours
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
def hash_password(password: str) -> str:
return pwd_context.hash(password)
def verify_password(plain_password: str, hashed_password: str) -> bool:
return pwd_context.verify(plain_password, hashed_password)
def create_access_token(data: dict) -> str:
to_encode = data.copy()
expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
to_encode.update({"exp": expire})
return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
def get_current_user(
credentials: HTTPAuthorizationCredentials = Depends(security),
db: Session = Depends(get_db),
) -> User:
token = credentials.credentials
credentials_exception = HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Could not validate credentials",
)
try:
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
email: str = payload.get("sub")
if email is None:
raise credentials_exception
except JWTError:
raise credentials_exception
user = db.query(User).filter(User.email == email).first()
if user is None:
raise credentials_exception
return user
def require_admin(current_user: User = Depends(get_current_user)) -> User:
if current_user.role != "admin":
raise HTTPException(
status_code=status.HTTP_403_FORBIDDEN,
detail="Admin privileges required",
)
return current_user
backend/app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..schemas import UserCreate, UserLogin, UserResponse, Token
from ..auth import hash_password, verify_password, create_access_token
router = APIRouter(prefix="/api/auth", tags=["Authentication"])
   
3 of 26 13-12-2026, 19:50
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
existing = db.query(User).filter(User.email == user_data.email).first()
if existing:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Email already registered",
)
role = user_data.role if user_data.role in ("user", "admin") else "user"
new_user = User(
email=user_data.email,
hashed_password=hash_password(user_data.password),
role=role,
)
db.add(new_user)
db.commit()
db.refresh(new_user)
return new_user
@router.post("/login", response_model=Token)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
user = db.query(User).filter(User.email == credentials.email).first()
if not user or not verify_password(credentials.password, user.hashed_password):
raise HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Invalid email or password",
)
token = create_access_token(data={"sub": user.email, "role": user.role})
return {
"access_token": token,
"token_type": "bearer",
"role": user.role,
"email": user.email,
}
Update backend/app/main.py
Add the auth router to main.py:
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Event Ticket Booking System")
app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
app.include_router(auth.router)
@app.get("/health")
def health_check():
return {"status": "ok"}
Run Pytest (Confirm GREEN) & Commit
From inside backend/:
pytest -v
All 4 tests should now PASS. Commit this Green step from the project root:
git add .
git commit -m "feat: implement user registration and JWT login endpoints" -m "Used Gemini to implement password hashing, JWT auth utilities, and /api/auth routes." -m "" -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>"
Let me know once your 4 tests pass and you're ready for Phase 3: Events API (CRUD + Search + Admin protection)!
User prompt: i have to write my account details right ?
Response: It depends on which part you're looking at:
• Git Author Setup (Yes — use your own details): If Git asks "Please tell me who you are" when you run git commit, set your name and the email linked to your GitHub account once in your terminal:
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
• The Co-authored-by line (No — keep it as Gemini): That line is only to credit the AI tool, so leave it exactly as Co-authored-by: Gemini <gemini@users.noreply.github.com>.
• GitHub Remote URL (Yes — use your GitHub username): Later, when you push to GitHub, replace <your-username> with your actual GitHub username.
Did Git ask you for your identity when you ran the commit, or are you ready for Phase 3 (Events API)?
User prompt: git add . git commit -m "chore: initialize FastAPI project with SQLite database and models Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models. Co-authored-by: Gemini <gemini@users.noreply.github.com>" in this step what i have to write in terminal after git add . bcecause the line says Co-authored-by:
Gemini <gemini@users.noreply.github.com>" can u explain
Response: You keep Co-authored-by: Gemini <gemini@users.noreply.github.com> exactly as it is—do not put your own name or email there.
Here is why:
• Git automatically records you as the main author (using your Git config).
• The Co-authored-by line is a standard GitHub trailer that Incubyte requires to show you used an AI tool on that commit.
What to type in your terminal
Because multi-line quotes can be annoying in Windows terminals, just copy-paste this single-line command after git add . and press Enter:
git commit -m "chore: initialize FastAPI project with SQLite database and models" -m "Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models." -m "" -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>"
Each -m adds a new paragraph/line to the commit message, and -m "" creates the blank space before the Co-authored-by line.
Once that runs, you can verify it worked by typing git log -1—you'll see your name as the Author and Gemini as the Co-author. Ready to move on to Phase 3 (Events API)?
User prompt: and how can i know that the git we are using is mine ?
Response: You can check which account Git is using in your terminal with a few quick commands.
1. Check your Git name and email: Run these two commands in your project folder:
git config user.name
git config user.email
Verification: The terminal prints your name and the email address linked to your GitHub account.
2. Fix it if it is blank or shows the wrong account: If nothing prints (or it shows someone else's details), set your own identity:
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
Verification: Re-run git config user.email and confirm your GitHub email now appears.
3. Check which GitHub repository it is connected to:
git remote -v
Verification: If you haven't linked GitHub yet, this will be blank (which is normal right now). Once linked later, it will show [https://github.com/](https://github.com/)<your-username>/....
4. Confirm your last commit shows you as the author:
git log -1
Verification: Look for the Author: line—it should show your name and email, while Co-authored-by: appears at the bottom for Gemini.
User prompt: (venv) PS D:\event-ticket-booking-system> git commit -m "chore: initialize FastAPI project with SQLite database and models" -m "Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models." -m "" -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>" error: pathspec 'Co-authored-by: Gemini
<gemini@users.noreply.github.com>' did not match any file(s) known to git
Response: PowerShell strips out empty "" arguments before sending them to Git, which caused Git to misread the last -m flag and treat the Co-authored-by line as a file name.
To fix this in PowerShell, use `n (PowerShell's newline character) inside a single -m flag instead of -m "":
1. Run the commit command:
git commit -m "chore: initialize FastAPI project with SQLite database and models`n`nUsed Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Verification: The terminal outputs a commit summary showing [main (root-commit) ...] and the list of created files.
2. Check the commit formatting:
git log -1
Verification: You should see your title, description, two blank lines, and the Co-authored-by: Gemini <gemini@users.noreply.github.com> line at the bottom.
Use this same `n format for all future commits in PowerShell.
User prompt: Author: 27Devanshu <devanshutrivedi25@gmail.com> Date: Sun Dec 13 18:40:58 2026 +0530 chore: initialize FastAPI project with SQLite database and models Used Gemini to scaffold the initial project structure, database connection, and SQLAlchemy models. Co-authored-by: Gemini <gemini@users.noreply.github.com> it is correct we can go
ahead
Response: That commit looks spot-on. (Quick reminder: make sure you've added and committed the Phase 2 Auth files from earlier using the same PowerShell `n commit format before starting Phase 3.)
Here is Phase 3: Events API (CRUD, Search & Admin Protection) using TDD.
Step 1 (RED): Write Failing Event Tests
backend/tests/test_events.py
from datetime import datetime, timedelta, timezone
   
4 of 26 13-12-2026, 19:50
def get_auth_headers(client, email, password, role="user"):
client.post(
"/api/auth/register",
json={"email": email, "password": password, "role": role},
)
res = client.post(
"/api/auth/login",
json={"email": email, "password": password},
)
token = res.json()["access_token"]
return {"Authorization": f"Bearer {token}"}
def future_iso(days=5):
return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()
def past_iso(days=5):
return (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
def test_admin_can_create_event(client):
headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
response = client.post(
"/api/events",
headers=headers,
json={
"event_code": "CON-001",
"name": "Coldplay Live",
"venue": "DY Patil Stadium",
"category": "concert",
"date_time": future_iso(10),
"ticket_price": 4500.0,
"seats_available": 100,
},
)
assert response.status_code == 201
data = response.json()
assert data["event_code"] == "CON-001"
assert data["seats_available"] == 100
def test_regular_user_cannot_create_event(client):
headers = get_auth_headers(client, "user@test.com", "user123", role="user")
response = client.post(
"/api/events",
headers=headers,
json={
"event_code": "CON-002",
"name": "Unauthorized Event",
"venue": "Hall A",
"category": "conference",
"date_time": future_iso(5),
"ticket_price": 500.0,
"seats_available": 50,
},
)
assert response.status_code == 403
def test_duplicate_event_code_rejected(client):
headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
payload = {
"event_code": "DUP-001",
"name": "Event One",
"venue": "Venue A",
"category": "sports",
"date_time": future_iso(5),
"ticket_price": 1000.0,
"seats_available": 50,
}
client.post("/api/events", headers=headers, json=payload)
response = client.post("/api/events", headers=headers, json=payload)
assert response.status_code == 400
assert "event code" in response.json()["detail"].lower()
def test_list_upcoming_events_excludes_past(client):
admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user_headers = get_auth_headers(client, "user@test.com", "user123", role="user")
client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": "FUT-001",
"name": "Future Show",
"venue": "Arena",
"category": "theatre",
"date_time": future_iso(7),
"ticket_price": 800.0,
"seats_available": 40,
},
)
client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": "PST-001",
"name": "Past Show",
"venue": "Arena",
"category": "theatre",
"date_time": past_iso(2),
"ticket_price": 800.0,
"seats_available": 40,
},
)
response = client.get("/api/events", headers=user_headers)
assert response.status_code == 200
events = response.json()
assert len(events) == 1
assert events[0]["event_code"] == "FUT-001"
def test_search_events_by_filters(client):
admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user_headers = get_auth_headers(client, "user@test.com", "user123", role="user")
client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": "TECH-01",
"name": "PyCon India",
"venue": "Bengaluru",
"category": "conference",
"date_time": future_iso(10),
"ticket_price": 1500.0,
"seats_available": 200,
},
)
client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": "MUS-01",
"name": "Arijit Singh Live",
"venue": "Ahmedabad",
"category": "concert",
"date_time": future_iso(15),
"ticket_price": 3000.0,
"seats_available": 500,
},
)
res = client.get(
"/api/events/search?category=concert&max_price=3500",
headers=user_headers,
)
assert res.status_code == 200
data = res.json()
assert len(data) == 1
assert data[0]["event_code"] == "MUS-01"
def test_admin_update_and_delete_event(client):
admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
create_res = client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": "UPD-01",
"name": "Old Name",
"venue": "Old Venue",
"category": "sports",
"date_time": future_iso(8),
"ticket_price": 500.0,
"seats_available": 30,
},
)
event_id = create_res.json()["id"]
# Update
upd_res = client.put(
f"/api/events/{event_id}",
headers=admin_headers,
json={"name": "New Name", "ticket_price": 750.0},
)
assert upd_res.status_code == 200
assert upd_res.json()["name"] == "New Name"
assert upd_res.json()["ticket_price"] == 750.0
   
5 of 26 13-12-2026, 19:50
# Delete
del_res = client.delete(f"/api/events/{event_id}", headers=admin_headers)
assert del_res.status_code == 200
Run Pytest (Confirm RED) & Commit
From backend/:
pytest -v
The new event tests should fail. Now commit from the project root:
git add .
git commit -m "test: add failing tests for events CRUD and search`n`nUsed Gemini to write pytest cases for event creation, admin access, unique event codes, upcoming listing, and search filters.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Step 2 (GREEN): Implement Events API
Update backend/app/schemas.py
Add these event schemas to the bottom of backend/app/schemas.py (keep the existing User/Token schemas at the top):
from datetime import datetime
from typing import Optional
class EventCreate(BaseModel):
event_code: str = Field(..., min_length=1)
name: str = Field(..., min_length=1)
venue: str = Field(..., min_length=1)
category: str = Field(..., min_length=1)
date_time: datetime
ticket_price: float = Field(..., ge=0)
seats_available: int = Field(..., ge=0)
class EventUpdate(BaseModel):
event_code: Optional[str] = Field(None, min_length=1)
name: Optional[str] = Field(None, min_length=1)
venue: Optional[str] = Field(None, min_length=1)
category: Optional[str] = Field(None, min_length=1)
date_time: Optional[datetime] = None
ticket_price: Optional[float] = Field(None, ge=0)
seats_available: Optional[int] = Field(None, ge=0)
class EventResponse(BaseModel):
id: int
event_code: str
name: str
venue: str
category: str
date_time: datetime
ticket_price: float
seats_available: int
model_config = {"from_attributes": True}
backend/app/routers/events.py
from datetime import datetime, timezone
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Event, User
from ..schemas import EventCreate, EventUpdate, EventResponse
from ..auth import get_current_user, require_admin
router = APIRouter(prefix="/api/events", tags=["Events"])
def to_naive_utc(dt: datetime) -> datetime:
if dt.tzinfo is not None:
return dt.astimezone(timezone.utc).replace(tzinfo=None)
return dt
@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
event_data: EventCreate,
db: Session = Depends(get_db),
_: User = Depends(require_admin),
):
existing = db.query(Event).filter(Event.event_code == event_data.event_code).first()
if existing:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail=f"Event code '{event_data.event_code}' already exists",
)
new_event = Event(
event_code=event_data.event_code,
name=event_data.name,
venue=event_data.venue,
category=event_data.category,
date_time=to_naive_utc(event_data.date_time),
ticket_price=event_data.ticket_price,
seats_available=event_data.seats_available,
)
db.add(new_event)
db.commit()
db.refresh(new_event)
return new_event
@router.get("", response_model=List[EventResponse])
def list_upcoming_events(
db: Session = Depends(get_db),
_: User = Depends(get_current_user),
):
now = datetime.now(timezone.utc).replace(tzinfo=None)
return (
db.query(Event)
.filter(Event.date_time > now)
.order_by(Event.date_time.asc())
.all()
)
@router.get("/search", response_model=List[EventResponse])
def search_events(
name: Optional[str] = Query(None),
venue: Optional[str] = Query(None),
category: Optional[str] = Query(None),
start_date: Optional[datetime] = Query(None),
end_date: Optional[datetime] = Query(None),
min_price: Optional[float] = Query(None, ge=0),
max_price: Optional[float] = Query(None, ge=0),
db: Session = Depends(get_db),
_: User = Depends(get_current_user),
):
query = db.query(Event)
if name:
query = query.filter(Event.name.ilike(f"%{name}%"))
if venue:
query = query.filter(Event.venue.ilike(f"%{venue}%"))
if category:
query = query.filter(Event.category.ilike(f"%{category}%"))
if start_date:
query = query.filter(Event.date_time >= to_naive_utc(start_date))
if end_date:
query = query.filter(Event.date_time <= to_naive_utc(end_date))
if min_price is not None:
query = query.filter(Event.ticket_price >= min_price)
if max_price is not None:
query = query.filter(Event.ticket_price <= max_price)
return query.order_by(Event.date_time.asc()).all()
@router.put("/{event_id}", response_model=EventResponse)
def update_event(
event_id: int,
event_data: EventUpdate,
db: Session = Depends(get_db),
_: User = Depends(require_admin),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
update_fields = event_data.model_dump(exclude_unset=True)
if "event_code" in update_fields and update_fields["event_code"] != event.event_code:
duplicate = (
db.query(Event)
.filter(Event.event_code == update_fields["event_code"])
.first()
)
if duplicate:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail=f"Event code '{update_fields['event_code']}' already exists",
)
if "date_time" in update_fields and update_fields["date_time"] is not None:
update_fields["date_time"] = to_naive_utc(update_fields["date_time"])
for key, value in update_fields.items():
setattr(event, key, value)
   
6 of 26 13-12-2026, 19:50
db.commit()
db.refresh(event)
return event
@router.delete("/{event_id}")
def delete_event(
event_id: int,
db: Session = Depends(get_db),
_: User = Depends(require_admin),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
db.delete(event)
db.commit()
return {"detail": "Event deleted successfully"}
Update backend/app/main.py
Import and include events.router:
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, events
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Event Ticket Booking System")
app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(events.router)
@app.get("/health")
def health_check():
return {"status": "ok"}
Run Pytest (Confirm GREEN) & Commit
From backend/:
pytest -v
All tests (Auth + Events) should PASS. Commit from the project root:
git add .
git commit -m "feat: implement events CRUD and search endpoints`n`nUsed Gemini to implement /api/events endpoints with admin protection, unique event code validation, and multi-field search.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Let me know once all tests pass and you're ready for Phase 4: Bookings, Add-Seats, and Cancellation Rules (TDD)!
User prompt: (venv) PS D:\event-ticket-booking-system\backend> pytest -v ======================================================================================================= test session starts
======================================================================================================= platform win32 -- Python 3.12.2, pytest-8.3.3, pluggy-1.7.0 -- D:\event-ticket-booking-system\backend\venv\Scripts\python.exe cachedir: .pytest_cache rootdir: D:\event-ticket-booking-system\backend plugins: anyio-4.16.0
collected 0 items ====================================================================================================== no tests ran in 0.02s ====================================================================================================== (venv) PS D:\event-ticket-booking-system\backend>
is it correct ?
Response: No, collected 0 items means pytest didn't find any test files to run. You want it to collect and run the tests (either failing in the RED step or passing in the GREEN step).
Check these three things in PowerShell from inside D:\event-ticket-booking-system\backend:
1. Check what is inside your tests folder:
ls tests
You should see conftest.py, test_auth.py, and/or test_events.py.
◦ If the folder is empty, you still need to create and save those files inside backend/tests/.
◦ If the filenames don't start with test_ (for example, events.py instead of test_events.py) or accidentally have .txt at the end, rename them to test_auth.py and test_events.py.
2. Make sure the files are saved: If you pasted the code in VS Code, press Ctrl + S on each test file.
3. Run pytest again pointing directly at the folder:
pytest tests/ -v
Once pytest finds them, you'll see collected 4 items (or collected 10 items if both test_auth.py and test_events.py are there). What does ls tests show for you?
User prompt: ls : Cannot find path 'D:\event-ticket-booking-system\backend\tests' because it does not exist. At line:1 char:1 + ls tests + ~~~~~~~~ + CategoryInfo : ObjectNotFound: (D:\event-ticket...m\backend\tests:String) [Get-ChildItem], ItemNotFoundException + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.GetChildItemCommand
Response: That explains it—PowerShell doesn't use the -p flag with mkdir, so the tests folder wasn't created earlier.
Run this from inside D:\event-ticket-booking-system\backend to create it:
mkdir tests
Now:
1. Inside backend\tests\, create conftest.py and test_auth.py (from Phase 2) and save them.
2. Run pytest -v again from backend\.
You should see collected 4 items—all FAILING if you haven't added the Phase 2 auth code yet (the RED step), or all PASSING if you already added it (the GREEN step).
Let me know what pytest -v outputs!
User prompt: but tests is already created so should i delete it ?
Response: No, don't delete it—it is probably just sitting in the wrong folder (like the root folder D:\event-ticket-booking-system\tests or inside backend\app\tests) instead of directly inside backend\.
1. Find where it is: Run this from D:\event-ticket-booking-system:
Get-ChildItem -Recurse -Directory -Filter "test*"
2. Move it into backend\:
◦ Easiest way: In VS Code's Explorer sidebar, just drag and drop the tests folder directly into the backend folder.
◦ Or via PowerShell (if it's currently in the root folder):
Move-Item tests backend\tests
3. Verify: Go back into backend and run pytest -v.
Once pytest -v finds and runs your tests, let me know the output!
User prompt: D:\event-ticket-booking-system\backend\venv\tests the path is this
Response: Aha, it ended up inside venv\ (which is also ignored by .gitignore, so Git wouldn't track it there either).
From inside D:\event-ticket-booking-system\backend, move it out of venv and run pytest:
Move-Item venv\tests tests
pytest -v
You should now see pytest collect and run your tests. Let me know what the output says!
User prompt: platform win32 -- Python 3.12.2, pytest-8.3.3, pluggy-1.7.0 -- D:\event-ticket-booking-system\backend\venv\Scripts\python.exe cachedir: .pytest_cache rootdir: D:\event-ticket-booking-system\backend plugins: anyio-4.16.0 collected 6 items tests/test_events.py::test_admin_can_create_event ERROR [ 16%] tests/
test_events.py::test_regular_user_cannot_create_event ERROR [ 33%] tests/test_events.py::test_duplicate_event_code_rejected ERROR [ 50%] tests/test_events.py::test_list_upcoming_events_excludes_past ERROR [ 66%] tests/test_events.py::test_search_events_by_filters ERROR [ 83%] tests/test_events.py::test_admin_update_and_delete_event ERROR
[100%] ============================================================================================================= ERRORS ==============================================================================================================
__________________________________________________________________________________________ ERROR at setup of test_admin_can_create_event __________________________________________________________________________________________ file D:\event-ticket-booking-system\backend\tests\test_events.py, line 25 def
test_admin_can_create_event(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name, anyio_backend_options, cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, pytestconfig, record_property,
record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures [testpath]' for help on them. D:\event-ticket-booking-system\backend\tests\test_events.py:25 _____________________________________________________________________________________ ERROR at setup of
test_regular_user_cannot_create_event _____________________________________________________________________________________ file D:\event-ticket-booking-system\backend\tests\test_events.py, line 46 def test_regular_user_cannot_create_event(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name,
anyio_backend_options, cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures
[testpath]' for help on them. D:\event-ticket-booking-system\backend\tests\test_events.py:46 ______________________________________________________________________________________ ERROR at setup of test_duplicate_event_code_rejected
_______________________________________________________________________________________ file D:\event-ticket-booking-system\backend\tests\test_events.py, line 64 def test_duplicate_event_code_rejected(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name, anyio_backend_options, cache, capfd,
capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures [testpath]' for help on them. D:\event-ticket-
booking-system\backend\tests\test_events.py:64 ____________________________________________________________________________________ ERROR at setup of test_list_upcoming_events_excludes_past ____________________________________________________________________________________ file D:\event-ticket-booking-
system\backend\tests\test_events.py, line 81 def test_list_upcoming_events_excludes_past(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name, anyio_backend_options, cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port,
free_udp_port_factory, monkeypatch, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures [testpath]' for help on them. D:\event-ticket-booking-system\backend\tests\test_events.py:81
_________________________________________________________________________________________ ERROR at setup of test_search_events_by_filters _________________________________________________________________________________________ file D:\event-ticket-booking-system\backend\tests\test_events.py, line 119 def
test_search_events_by_filters(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name, anyio_backend_options, cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, pytestconfig, record_property,
record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures [testpath]' for help on them. D:\event-ticket-booking-system\backend\tests\test_events.py:119 ______________________________________________________________________________________ ERROR at setup of
test_admin_update_and_delete_event _______________________________________________________________________________________ file D:\event-ticket-booking-system\backend\tests\test_events.py, line 160 def test_admin_update_and_delete_event(client): E fixture 'client' not found > available fixtures: anyio_backend, anyio_backend_name,
anyio_backend_options, cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory > use 'pytest --fixtures
[testpath]' for help on them. D:\event-ticket-booking-system\backend\tests\test_events.py:160 ===================================================================================================== short test summary info
===================================================================================================== ERROR tests/test_events.py::test_admin_can_create_event ERROR tests/test_events.py::test_regular_user_cannot_create_event ERROR tests/test_events.py::test_duplicate_event_code_rejected ERROR tests/
test_events.py::test_list_upcoming_events_excludes_past ERROR tests/test_events.py::test_search_events_by_filters ERROR tests/test_events.py::test_admin_update_and_delete_event
Response: fixture 'client' not found means conftest.py is missing from your backend/tests/ folder (and notice test_auth.py wasn't collected either).
Create backend/tests/conftest.py and paste this code into it:
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
TEST_DATABASE_URL = "sqlite:///./test_events.db"
engine = create_engine(
TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
   
7 of 26 13-12-2026, 19:50
@pytest.fixture(scope="function")
def db_session():
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
db = TestingSessionLocal()
try:
yield db
finally:
db.close()
@pytest.fixture(scope="function")
def client(db_session):
def override_get_db():
try:
yield db_session
finally:
pass
app.dependency_overrides[get_db] = override_get_db
with TestClient(app) as c:
yield c
app.dependency_overrides.clear()
Save the file, then run pytest -v again from backend/. Let me know what you see!
User prompt: ImportError while loading conftest 'D:\event-ticket-booking-system\backend\tests\conftest.py'. tests\conftest.py:6: in <module> from app.main import app venv\app\main.py:4: in <module> from .routers import auth, events venv\app\routers\events.py:8: in <module> from ..schemas import EventCreate, EventUpdate, EventResponse
venv\app\schemas.py:5: in <module> class EventCreate(BaseModel): E NameError: name 'BaseModel' is not defined
Response: Two quick things showed up in that error:
1. Your app folder is also sitting inside venv\app (which Git ignores because of .gitignore). Let's move it out to backend\app.
2. In schemas.py, the from pydantic import BaseModel... line got overwritten when you pasted the Event schemas.
Step 1: Move app out of venv
From inside D:\event-ticket-booking-system\backend, run:
Move-Item venv\app app
Step 2: Fix backend/app/schemas.py
Replace the entire contents of backend/app/schemas.py with this complete file (it has both Auth and Event schemas together):
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
class UserCreate(BaseModel):
email: EmailStr
password: str = Field(..., min_length=6)
role: str = "user" # "user" or "admin"
class UserLogin(BaseModel):
email: EmailStr
password: str
class UserResponse(BaseModel):
id: int
email: EmailStr
role: str
model_config = {"from_attributes": True}
class Token(BaseModel):
access_token: str
token_type: str
role: str
email: EmailStr
class EventCreate(BaseModel):
event_code: str = Field(..., min_length=1)
name: str = Field(..., min_length=1)
venue: str = Field(..., min_length=1)
category: str = Field(..., min_length=1)
date_time: datetime
ticket_price: float = Field(..., ge=0)
seats_available: int = Field(..., ge=0)
class EventUpdate(BaseModel):
event_code: Optional[str] = Field(None, min_length=1)
name: Optional[str] = Field(None, min_length=1)
venue: Optional[str] = Field(None, min_length=1)
category: Optional[str] = Field(None, min_length=1)
date_time: Optional[datetime] = None
ticket_price: Optional[float] = Field(None, ge=0)
seats_available: Optional[int] = Field(None, ge=0)
class EventResponse(BaseModel):
id: int
event_code: str
name: str
venue: str
category: str
date_time: datetime
ticket_price: float
seats_available: int
model_config = {"from_attributes": True}
Step 3: Run Pytest Again
Save schemas.py and run:
pytest -v
Let me know if your tests pass now!
User prompt: ImportError while loading conftest 'D:\event-ticket-booking-system\backend\tests\conftest.py'. tests\conftest.py:6: in <module> from app.main import app E ModuleNotFoundError: No module named 'app' (venv) PS D:\event-ticket-booking-system\backend>
Response: When you run pytest directly on Windows, Python doesn't always add the current folder (backend/) to its search path.
Run it with python -m instead from D:\event-ticket-booking-system\backend:
python -m pytest -v
To make plain pytest -v work every time too, create a file named backend/pytest.ini with these two lines:
[pytest]
pythonpath = .
(If python -m pytest -v still says No module named 'app', run ls in backend/ and make sure you see the app folder directly inside it.)
Let me know if your tests pass now!
User prompt: (venv) PS D:\event-ticket-booking-system\backend> python -m pytest -v ImportError while loading conftest 'D:\event-ticket-booking-system\backend\tests\conftest.py'. tests\conftest.py:6: in <module> from app.main import app app\main.py:4: in <module> from .routers import auth, events app\routers\events.py:9: in <module> from ..auth import
get_current_user, require_admin E ImportError: cannot import name 'get_current_user' from 'app.auth' (D:\event-ticket-booking-system\backend\app\auth.py)
Response: Your backend/app/auth.py file is either empty or missing the get_current_user and require_admin functions.
Open backend/app/auth.py, paste this complete code, and save (Ctrl + S):
import os
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from .database import get_db
from .models import User
SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-dev-key-change-in-prod")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 # 24 hours
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
def hash_password(password: str) -> str:
return pwd_context.hash(password)
def verify_password(plain_password: str, hashed_password: str) -> bool:
return pwd_context.verify(plain_password, hashed_password)
def create_access_token(data: dict) -> str:
to_encode = data.copy()
expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
to_encode.update({"exp": expire})
return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
def get_current_user(
credentials: HTTPAuthorizationCredentials = Depends(security),
db: Session = Depends(get_db),
) -> User:
token = credentials.credentials
   
8 of 26 13-12-2026, 19:50
credentials_exception = HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Could not validate credentials",
)
try:
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
email: str = payload.get("sub")
if email is None:
raise credentials_exception
except JWTError:
raise credentials_exception
user = db.query(User).filter(User.email == email).first()
if user is None:
raise credentials_exception
return user
def require_admin(current_user: User = Depends(get_current_user)) -> User:
if current_user.role != "admin":
raise HTTPException(
status_code=status.HTTP_403_FORBIDDEN,
detail="Admin privileges required",
)
return current_user
Now run python -m pytest -v again from backend/. Let me know what happens!
User prompt: ImportError while loading conftest 'D:\event-ticket-booking-system\backend\tests\conftest.py'. tests\conftest.py:6: in <module> from app.main import app app\main.py:4: in <module> from .routers import auth, events E ImportError: cannot import name 'auth' from 'app.routers' (D:\event-ticket-booking-system\backend\app\routers\__init__.py)
Response: backend/app/routers/auth.py is missing. Create that file, paste this code into it, and save (Ctrl + S):
backend/app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..schemas import UserCreate, UserLogin, UserResponse, Token
from ..auth import hash_password, verify_password, create_access_token
router = APIRouter(prefix="/api/auth", tags=["Authentication"])
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
existing = db.query(User).filter(User.email == user_data.email).first()
if existing:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Email already registered",
)
role = user_data.role if user_data.role in ("user", "admin") else "user"
new_user = User(
email=user_data.email,
hashed_password=hash_password(user_data.password),
role=role,
)
db.add(new_user)
db.commit()
db.refresh(new_user)
return new_user
@router.post("/login", response_model=Token)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
user = db.query(User).filter(User.email == credentials.email).first()
if not user or not verify_password(credentials.password, user.hashed_password):
raise HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Invalid email or password",
)
token = create_access_token(data={"sub": user.email, "role": user.role})
return {
"access_token": token,
"token_type": "bearer",
"role": user.role,
"email": user.email,
}
Now run python -m pytest -v again from backend/. Let me know the result!
User prompt: ImportError while loading conftest 'D:\event-ticket-booking-system\backend\tests\conftest.py'. tests\conftest.py:6: in <module> from app.main import app app\main.py:4: in <module> from .routers import auth, events app\routers\events.py:9: in <module> from ..auth import get_current_user, require_admin app\auth.py:4: in <module> from ..database
import get_db E ImportError: attempted relative import beyond top-level package (venv) PS D:\event-ticket-booking-system\backend>
Response: backend/app/auth.py is using ..database (two dots), which tries to look outside the app folder. Because auth.py is directly inside app/, it needs one dot (.database).
It also looks like line 4 of your app/auth.py might have the code meant for app/routers/auth.py. Double-check these two files:
1. backend/app/auth.py — should contain hash_password, create_access_token, get_current_user, and require_admin, with one dot on the imports:
from .database import get_db
from .models import User
2. backend/app/routers/auth.py — should contain the /register and /login endpoints, with two dots on the imports:
from ..database import get_db
from ..models import User
Save both files (Ctrl + S) and run:
python -m pytest -v
Let me know if all 6 event tests pass now!
User prompt: app and router bot folder should have own auth file ?
Response: Yes—both folders have their own auth.py, and each one has a different job:
• backend/app/auth.py (Security helpers): Handles password hashing, JWT token creation/verification, get_current_user, and require_admin. Uses one dot for imports (from .database import get_db).
• backend/app/routers/auth.py (API routes): Defines the POST /api/auth/register and POST /api/auth/login endpoints. Uses two dots for imports (from ..database import get_db).
Once both files have their respective code saved, run python -m pytest -v from backend/ and let me know if your tests pass!
User prompt: can u give me code for both folder
Response: Here is the exact code for both files.
1. backend/app/auth.py
import os
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from .database import get_db
from .models import User
SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-dev-key-change-in-prod")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 # 24 hours
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
def hash_password(password: str) -> str:
return pwd_context.hash(password)
def verify_password(plain_password: str, hashed_password: str) -> bool:
return pwd_context.verify(plain_password, hashed_password)
def create_access_token(data: dict) -> str:
to_encode = data.copy()
expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
to_encode.update({"exp": expire})
return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
def get_current_user(
credentials: HTTPAuthorizationCredentials = Depends(security),
db: Session = Depends(get_db),
) -> User:
token = credentials.credentials
credentials_exception = HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Could not validate credentials",
)
try:
payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
email: str = payload.get("sub")
if email is None:
raise credentials_exception
except JWTError:
raise credentials_exception
user = db.query(User).filter(User.email == email).first()
if user is None:
raise credentials_exception
   
9 of 26 13-12-2026, 19:50
return user
def require_admin(current_user: User = Depends(get_current_user)) -> User:
if current_user.role != "admin":
raise HTTPException(
status_code=status.HTTP_403_FORBIDDEN,
detail="Admin privileges required",
)
return current_user
2. backend/app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..schemas import UserCreate, UserLogin, UserResponse, Token
from ..auth import hash_password, verify_password, create_access_token
router = APIRouter(prefix="/api/auth", tags=["Authentication"])
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
existing = db.query(User).filter(User.email == user_data.email).first()
if existing:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Email already registered",
)
role = user_data.role if user_data.role in ("user", "admin") else "user"
new_user = User(
email=user_data.email,
hashed_password=hash_password(user_data.password),
role=role,
)
db.add(new_user)
db.commit()
db.refresh(new_user)
return new_user
@router.post("/login", response_model=Token)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
user = db.query(User).filter(User.email == credentials.email).first()
if not user or not verify_password(credentials.password, user.hashed_password):
raise HTTPException(
status_code=status.HTTP_401_UNAUTHORIZED,
detail="Invalid email or password",
)
token = create_access_token(data={"sub": user.email, "role": user.role})
return {
"access_token": token,
"token_type": "bearer",
"role": user.role,
"email": user.email,
}
Save both files (Ctrl + S) and run:
python -m pytest -v
Let me know if all tests pass now!
User prompt: (venv) PS D:\event-ticket-booking-system\backend> python -m pytest -v ======================================================================================================= test session starts
======================================================================================================= platform win32 -- Python 3.12.2, pytest-8.3.3, pluggy-1.7.0 -- D:\event-ticket-booking-system\backend\venv\Scripts\python.exe cachedir: .pytest_cache rootdir: D:\event-ticket-booking-system\backend configfile: pytest.ini
plugins: anyio-4.16.0 collected 6 items tests/test_events.py::test_admin_can_create_event PASSED [ 16%] tests/test_events.py::test_regular_user_cannot_create_event PASSED [ 33%] tests/test_events.py::test_duplicate_event_code_rejected PASSED [ 50%] tests/test_events.py::test_list_upcoming_events_excludes_past PASSED [ 66%] tests/
test_events.py::test_search_events_by_filters PASSED [ 83%] tests/test_events.py::test_admin_update_and_delete_event PASSED [100%] ======================================================================================================== warnings summary
========================================================================================================= venv\Lib\site-packages\starlette\testclient.py:40 D:\event-ticket-booking-system\backend\venv\Lib\site-packages\starlette\testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use
anyio.from_thread.BlockingPortal instead. _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]] tests/test_events.py: 13 warnings D:\event-ticket-booking-system\backend\venv\Lib\site-packages\jose\jwt.py:311: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use
timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC). now = timegm(datetime.utcnow().utctimetuple())
Response: All 6 event tests passed! Commit this working state from the project root (cd ..) first:
git add .
git commit -m "feat: implement auth and events CRUD with search endpoints`n`nUsed Gemini to implement JWT authentication, admin-protected event CRUD, and search filters, verified with pytest.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Now let's do Phase 4: Bookings, Add-Seats & Cancellation Rules (TDD).
Step 1 (RED): Write Failing Booking Tests
backend/tests/test_bookings.py
from datetime import datetime, timedelta, timezone
def get_auth_headers(client, email, password, role="user"):
client.post(
"/api/auth/register",
json={"email": email, "password": password, "role": role},
)
res = client.post(
"/api/auth/login",
json={"email": email, "password": password},
)
token = res.json()["access_token"]
return {"Authorization": f"Bearer {token}"}
def create_sample_event(client, admin_headers, code="BK-001", days_offset=5, seats=10, price=500.0):
dt = (datetime.now(timezone.utc) + timedelta(days=days_offset)).isoformat()
res = client.post(
"/api/events",
headers=admin_headers,
json={
"event_code": code,
"name": "Sample Concert",
"venue": "Main Arena",
"category": "concert",
"date_time": dt,
"ticket_price": price,
"seats_available": seats,
},
)
return res.json()
def test_book_tickets_success_and_deducts_seats(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user = get_auth_headers(client, "user@test.com", "user123", role="user")
event = create_sample_event(client, admin, seats=10, price=500.0)
res = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 3})
assert res.status_code == 201
booking = res.json()
assert booking["tickets"] == 3
assert booking["total_price"] == 1500.0
assert booking["status"] == "confirmed"
# Verify seats decreased from 10 to 7
events = client.get("/api/events", headers=user).json()
assert events[0]["seats_available"] == 7
def test_book_more_than_available_or_invalid_count_rejected(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user = get_auth_headers(client, "user@test.com", "user123", role="user")
event = create_sample_event(client, admin, seats=5)
# Exceeds seats
res_over = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 6})
assert res_over.status_code == 400
# Zero tickets
res_zero = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 0})
assert res_zero.status_code == 422
# Verify seats did not change
events = client.get("/api/events", headers=user).json()
assert events[0]["seats_available"] == 5
def test_cannot_book_past_event(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user = get_auth_headers(client, "user@test.com", "user123", role="user")
past_event = create_sample_event(client, admin, code="PAST-01", days_offset=-2, seats=10)
res = client.post(f"/api/events/{past_event['id']}/book", headers=user, json={"tickets": 1})
assert res.status_code == 400
assert "past" in res.json()["detail"].lower() or "started" in res.json()["detail"].lower()
def test_admin_can_add_seats_regular_user_cannot(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user = get_auth_headers(client, "user@test.com", "user123", role="user")
event = create_sample_event(client, admin, seats=10)
res_user = client.post(f"/api/events/{event['id']}/add-seats", headers=user, json={"seats": 20})
assert res_user.status_code == 403
res_admin = client.post(f"/api/events/{event['id']}/add-seats", headers=admin, json={"seats": 20})
assert res_admin.status_code == 200
assert res_admin.json()["seats_available"] == 30
def test_view_my_bookings_only_shows_own(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user")
   
10 of 26 13-12-2026, 19:50
user2 = get_auth_headers(client, "u2@test.com", "pass123", role="user")
event = create_sample_event(client, admin, seats=20)
client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 2})
client.post(f"/api/events/{event['id']}/book", headers=user2, json={"tickets": 4})
res = client.get("/api/bookings/me", headers=user1)
assert res.status_code == 200
bookings = res.json()
assert len(bookings) == 1
assert bookings[0]["tickets"] == 2
def test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user(client):
admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user")
user2 = get_auth_headers(client, "u2@test.com", "pass123", role="user")
event = create_sample_event(client, admin, seats=10)
booking = client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 4}).json()
# Another user cannot cancel it
res_other = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user2)
assert res_other.status_code == 403
# Owner cancels it
res_cancel = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user1)
assert res_cancel.status_code == 200
assert res_cancel.json()["status"] == "cancelled"
# Seats returned to 10
events = client.get("/api/events", headers=user1).json()
assert events[0]["seats_available"] == 10
# Cannot cancel twice
res_twice = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user1)
assert res_twice.status_code == 400
Run Pytest (Confirm RED) & Commit
From backend/:
python -m pytest -v
The 6 new booking tests should fail (404). Commit this Red step from the project root (cd ..):
git add .
git commit -m "test: add failing tests for ticket booking, add-seats, and cancellation`n`nUsed Gemini to write pytest cases covering booking rules, past-event rejection, admin add-seats, and cancellation constraints.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Step 2 (GREEN): Implement Bookings API
Update backend/app/schemas.py
Add these schemas to the bottom of backend/app/schemas.py:
class BookingCreate(BaseModel):
tickets: int = Field(..., ge=1)
class AddSeatsRequest(BaseModel):
seats: int = Field(..., ge=1)
class BookingResponse(BaseModel):
id: int
user_id: int
event_id: int
tickets: int
total_price: float
booked_at: datetime
status: str
event: Optional[EventResponse] = None
model_config = {"from_attributes": True}
backend/app/routers/bookings.py
from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from ..database import get_db
from ..models import Event, Booking, User
from ..schemas import BookingCreate, BookingResponse, AddSeatsRequest, EventResponse
from ..auth import get_current_user, require_admin
router = APIRouter(prefix="/api", tags=["Bookings"])
@router.post("/events/{event_id}/book", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def book_tickets(
event_id: int,
booking_data: BookingCreate,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
now = datetime.now(timezone.utc).replace(tzinfo=None)
if event.date_time <= now:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Cannot book tickets for a past or already started event",
)
if booking_data.tickets > event.seats_available:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail=f"Only {event.seats_available} seats available",
)
event.seats_available -= booking_data.tickets
total_price = event.ticket_price * booking_data.tickets
new_booking = Booking(
user_id=current_user.id,
event_id=event.id,
tickets=booking_data.tickets,
total_price=total_price,
status="confirmed",
)
db.add(new_booking)
db.commit()
db.refresh(new_booking)
return new_booking
@router.post("/events/{event_id}/add-seats", response_model=EventResponse)
def add_seats(
event_id: int,
data: AddSeatsRequest,
db: Session = Depends(get_db),
_: User = Depends(require_admin),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
event.seats_available += data.seats
db.commit()
db.refresh(event)
return event
@router.get("/bookings/me", response_model=List[BookingResponse])
def get_my_bookings(
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
return (
db.query(Booking)
.options(joinedload(Booking.event))
.filter(Booking.user_id == current_user.id)
.order_by(Booking.booked_at.desc())
.all()
)
@router.post("/bookings/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
booking_id: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
booking = (
db.query(Booking)
.options(joinedload(Booking.event))
.filter(Booking.id == booking_id)
.first()
)
if not booking:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
if booking.user_id != current_user.id:
raise HTTPException(
status_code=status.HTTP_403_FORBIDDEN,
detail="You can only cancel your own bookings",
)
if booking.status == "cancelled":
raise HTTPException(
   
11 of 26 13-12-2026, 19:50
status_code=status.HTTP_400_BAD_REQUEST,
detail="Booking is already cancelled",
)
now = datetime.now(timezone.utc).replace(tzinfo=None)
if booking.event.date_time <= now:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Cannot cancel a booking after the event has started",
)
booking.status = "cancelled"
booking.event.seats_available += booking.tickets
db.commit()
db.refresh(booking)
return booking
Update backend/app/main.py
Import and include bookings.router:
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, events, bookings
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Event Ticket Booking System")
app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(events.router)
app.include_router(bookings.router)
@app.get("/health")
def health_check():
return {"status": "ok"}
Run Pytest (Confirm GREEN) & Commit
From backend/:
python -m pytest -v
All 12 tests should now PASS. Commit from the project root (cd ..):
git add .
git commit -m "feat: implement booking, add-seats, and cancellation endpoints`n`nUsed Gemini to implement /api/events/{id}/book, /add-seats, /api/bookings/me, and /cancel with full business rule validation.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Let me know once all 12 tests pass and we'll move straight into Phase 5: React + Tailwind Frontend!
User prompt: (venv) PS D:\event-ticket-booking-system\backend> python -m pytest -v ======================================================================================================= test session starts
======================================================================================================= platform win32 -- Python 3.12.2, pytest-8.3.3, pluggy-1.7.0 -- D:\event-ticket-booking-system\backend\venv\Scripts\python.exe cachedir: .pytest_cache rootdir: D:\event-ticket-booking-system\backend configfile: pytest.ini
plugins: anyio-4.16.0 collected 12 items tests/test_bookings.py::test_book_tickets_success_and_deducts_seats FAILED [ 8%] tests/test_bookings.py::test_book_more_than_available_or_invalid_count_rejected FAILED [ 16%] tests/test_bookings.py::test_cannot_book_past_event FAILED [ 25%] tests/
test_bookings.py::test_admin_can_add_seats_regular_user_cannot FAILED [ 33%] tests/test_bookings.py::test_view_my_bookings_only_shows_own FAILED [ 41%] tests/test_bookings.py::test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user FAILED [ 50%] tests/test_events.py::test_admin_can_create_event PASSED [ 58%] tests/
test_events.py::test_regular_user_cannot_create_event PASSED [ 66%] tests/test_events.py::test_duplicate_event_code_rejected PASSED [ 75%] tests/test_events.py::test_list_upcoming_events_excludes_past PASSED [ 83%] tests/test_events.py::test_search_events_by_filters PASSED [ 91%] tests/test_events.py::test_admin_update_and_delete_event
PASSED [100%] ============================================================================================================ FAILURES =============================================================================================================
___________________________________________________________________________________________ test_book_tickets_success_and_deducts_seats ___________________________________________________________________________________________ client = <starlette.testclient.TestClient object at 0x000001DFC4122CF0> def
test_book_tickets_success_and_deducts_seats(client): admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin") user = get_auth_headers(client, "user@test.com", "user123", role="user") event = create_sample_event(client, admin, seats=10, price=500.0) res = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 3}) >
assert res.status_code == 201 E assert 404 == 201 E + where 404 = <Response [404 Not Found]>.status_code tests\test_bookings.py:41: AssertionError _____________________________________________________________________________________ test_book_more_than_available_or_invalid_count_rejected
_____________________________________________________________________________________ client = <starlette.testclient.TestClient object at 0x000001DFC4136DE0> def test_book_more_than_available_or_invalid_count_rejected(client): admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin") user =
get_auth_headers(client, "user@test.com", "user123", role="user") event = create_sample_event(client, admin, seats=5) # Exceeds seats res_over = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 6}) > assert res_over.status_code == 400 E assert 404 == 400 E + where 404 = <Response [404 Not Found]>.status_code
tests\test_bookings.py:59: AssertionError ___________________________________________________________________________________________________ test_cannot_book_past_event ___________________________________________________________________________________________________ client = <starlette.testclient.TestClient
object at 0x000001DFC4181250> def test_cannot_book_past_event(client): admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin") user = get_auth_headers(client, "user@test.com", "user123", role="user") past_event = create_sample_event(client, admin, code="PAST-01", days_offset=-2, seats=10) res = client.post(f"/api/events/
{past_event['id']}/book", headers=user, json={"tickets": 1}) > assert res.status_code == 400 E assert 404 == 400 E + where 404 = <Response [404 Not Found]>.status_code tests\test_bookings.py:76: AssertionError __________________________________________________________________________________________
test_admin_can_add_seats_regular_user_cannot ___________________________________________________________________________________________ client = <starlette.testclient.TestClient object at 0x000001DFC4191FA0> def test_admin_can_add_seats_regular_user_cannot(client): admin = get_auth_headers(client, "admin@test.com",
"admin123", role="admin") user = get_auth_headers(client, "user@test.com", "user123", role="user") event = create_sample_event(client, admin, seats=10) res_user = client.post(f"/api/events/{event['id']}/add-seats", headers=user, json={"seats": 20}) > assert res_user.status_code == 403 E assert 404 == 403 E + where 404 = <Response [404 Not
Found]>.status_code tests\test_bookings.py:86: AssertionError ______________________________________________________________________________________________ test_view_my_bookings_only_shows_own _______________________________________________________________________________________________ client =
<starlette.testclient.TestClient object at 0x000001DFC4191550> def test_view_my_bookings_only_shows_own(client): admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin") user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user") user2 = get_auth_headers(client, "u2@test.com", "pass123", role="user") event =
create_sample_event(client, admin, seats=20) client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 2}) client.post(f"/api/events/{event['id']}/book", headers=user2, json={"tickets": 4}) res = client.get("/api/bookings/me", headers=user1) > assert res.status_code == 200 E assert 404 == 200 E + where 404 = <Response [404 Not
Found]>.status_code tests\test_bookings.py:103: AssertionError ____________________________________________________________________________ test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user _____________________________________________________________________________ client =
<starlette.testclient.TestClient object at 0x000001DFC42397F0> def test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user(client): admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin") user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user") user2 = get_auth_headers(client, "u2@test.com",
"pass123", role="user") event = create_sample_event(client, admin, seats=10) booking = client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 4}).json() # Another user cannot cancel it > res_other = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user2) E KeyError: 'id' tests\test_bookings.py:118: KeyError
======================================================================================================== warnings summary ========================================================================================================= venv\Lib\site-packages\starlette\testclient.py:40 D:\event-ticket-
booking-system\backend\venv\Lib\site-packages\starlette\testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead. _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]] tests/test_bookings.py: 6 warnings tests/test_events.py: 13 warnings D:\event-
ticket-booking-system\backend\venv\Lib\site-packages\jose\jwt.py:311: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC). now = timegm(datetime.utcnow().utctimetuple()) -- Docs: https://docs.pytest.org/
en/stable/how-to/capture-warnings.html ===================================================================================================== short test summary info ===================================================================================================== FAILED tests/
test_bookings.py::test_book_tickets_success_and_deducts_seats - assert 404 == 201 FAILED tests/test_bookings.py::test_book_more_than_available_or_invalid_count_rejected - assert 404 == 400 FAILED tests/test_bookings.py::test_cannot_book_past_event - assert 404 == 400 FAILED tests/
test_bookings.py::test_admin_can_add_seats_regular_user_cannot - assert 404 == 403 FAILED tests/test_bookings.py::test_view_my_bookings_only_shows_own - assert 404 == 200 FAILED tests/test_bookings.py::test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user - KeyError: 'id'
============================================================================================ 6 failed, 6 passed, 20 warnings in 19.56s ===
Response: That is the exact RED step of TDD—all 6 existing event tests passed, and all 6 new booking tests failed with 404 Not Found because the booking endpoints aren't wired up yet.
Now do these two steps:
1. Commit the RED step (from the project root D:\event-ticket-booking-system):
git add .
git commit -m "test: add failing tests for ticket booking, add-seats, and cancellation`n`nUsed Gemini to write pytest cases covering booking rules, past-event rejection, admin add-seats, and cancellation constraints.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
2. Implement the GREEN step: Add the code from Step 2 (GREEN) above into:
◦ backend/app/schemas.py (add BookingCreate, AddSeatsRequest, BookingResponse)
◦ backend/app/routers/bookings.py (create this file)
◦ backend/app/main.py (import bookings and add app.include_router(bookings.router))
3. Re-run pytest from backend/:
python -m pytest -v
Once all 12 tests pass, commit the GREEN step and let me know—we'll jump straight into Phase 5: React + Tailwind Frontend!
User prompt: Implement the GREEN step: Add the code from Step 2 (GREEN) above into: backend/app/schemas.py (add BookingCreate, AddSeatsRequest, BookingResponse) backend/app/routers/bookings.py (create this file) backend/app/main.py (import bookings and add app.include_router(bookings.router)) for this step where is code ?
Response: Here is the exact code for all three files:
1. backend/app/schemas.py
Add these three classes to the bottom of backend/app/schemas.py (keep all existing User and Event schemas above them):
class BookingCreate(BaseModel):
tickets: int = Field(..., ge=1)
class AddSeatsRequest(BaseModel):
seats: int = Field(..., ge=1)
class BookingResponse(BaseModel):
id: int
user_id: int
event_id: int
tickets: int
total_price: float
booked_at: datetime
status: str
event: Optional[EventResponse] = None
model_config = {"from_attributes": True}
2. backend/app/routers/bookings.py
Create this new file and paste the full code:
from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from ..database import get_db
from ..models import Event, Booking, User
from ..schemas import BookingCreate, BookingResponse, AddSeatsRequest, EventResponse
from ..auth import get_current_user, require_admin
router = APIRouter(prefix="/api", tags=["Bookings"])
@router.post("/events/{event_id}/book", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def book_tickets(
event_id: int,
booking_data: BookingCreate,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
now = datetime.now(timezone.utc).replace(tzinfo=None)
if event.date_time <= now:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Cannot book tickets for a past or already started event",
)
if booking_data.tickets > event.seats_available:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail=f"Only {event.seats_available} seats available",
)
   
12 of 26 13-12-2026, 19:50
event.seats_available -= booking_data.tickets
total_price = event.ticket_price * booking_data.tickets
new_booking = Booking(
user_id=current_user.id,
event_id=event.id,
tickets=booking_data.tickets,
total_price=total_price,
status="confirmed",
)
db.add(new_booking)
db.commit()
db.refresh(new_booking)
return new_booking
@router.post("/events/{event_id}/add-seats", response_model=EventResponse)
def add_seats(
event_id: int,
data: AddSeatsRequest,
db: Session = Depends(get_db),
_: User = Depends(require_admin),
):
event = db.query(Event).filter(Event.id == event_id).first()
if not event:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
event.seats_available += data.seats
db.commit()
db.refresh(event)
return event
@router.get("/bookings/me", response_model=List[BookingResponse])
def get_my_bookings(
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
return (
db.query(Booking)
.options(joinedload(Booking.event))
.filter(Booking.user_id == current_user.id)
.order_by(Booking.booked_at.desc())
.all()
)
@router.post("/bookings/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
booking_id: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_user),
):
booking = (
db.query(Booking)
.options(joinedload(Booking.event))
.filter(Booking.id == booking_id)
.first()
)
if not booking:
raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
if booking.user_id != current_user.id:
raise HTTPException(
status_code=status.HTTP_403_FORBIDDEN,
detail="You can only cancel your own bookings",
)
if booking.status == "cancelled":
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Booking is already cancelled",
)
now = datetime.now(timezone.utc).replace(tzinfo=None)
if booking.event.date_time <= now:
raise HTTPException(
status_code=status.HTTP_400_BAD_REQUEST,
detail="Cannot cancel a booking after the event has started",
)
booking.status = "cancelled"
booking.event.seats_available += booking.tickets
db.commit()
db.refresh(booking)
return booking
3. backend/app/main.py
Replace the contents of backend/app/main.py with this:
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, events, bookings
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Event Ticket Booking System")
app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(events.router)
app.include_router(bookings.router)
@app.get("/health")
def health_check():
return {"status": "ok"}
Verify (GREEN) & Commit
Save all three files (Ctrl + S), then from backend/ run:
python -m pytest -v
Once all 12 tests pass, go to the project root (cd ..) and commit:
git add .
git commit -m "feat: implement booking, add-seats, and cancellation endpoints`n`nUsed Gemini to implement /api/events/{id}/book, /add-seats, /api/bookings/me, and /cancel with full business rule validation.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Let me know when all 12 tests are green and we'll move to Phase 5: React + Tailwind Frontend!
User prompt: done
Response: Awesome! Your entire backend API is now built and verified with 12 passing tests.
Here is Phase 5: React + Tailwind Frontend.
1. Terminal Setup
Open a terminal in your project root (D:\event-ticket-booking-system) and run:
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install axios react-router-dom tailwindcss @tailwindcss/vite
Create the pages folder inside frontend\src:
mkdir src\pages
2. Code by Filename
frontend/vite.config.js
Replace the file with this so Tailwind CSS v4 works automatically:
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
export default defineConfig({
plugins: [react(), tailwindcss()],
})
frontend/src/index.css
Replace the entire file with this single line:
@import "tailwindcss";
frontend/src/api.js
Handles all API calls to your FastAPI backend and automatically attaches the JWT token.
import axios from "axios";
const api = axios.create({
baseURL: "http://127.0.0.1:8000/api",
});
api.interceptors.request.use((config) => {
const token = localStorage.getItem("token");
if (token) {
   
13 of 26 13-12-2026, 19:50
config.headers.Authorization = `Bearer ${token}`;
}
return config;
});
export default api;
frontend/src/pages/AuthPage.jsx
Handles both Login and Register (including role selection so you can easily test both User and Admin accounts).
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api";
export default function AuthPage({ onAuthSuccess }) {
const [isLogin, setIsLogin] = useState(true);
const [email, setEmail] = useState("");
const [password, setPassword] = useState("");
const [role, setRole] = useState("user");
const [error, setError] = useState("");
const [message, setMessage] = useState("");
const navigate = useNavigate();
const handleSubmit = async (e) => {
e.preventDefault();
setError("");
setMessage("");
try {
if (isLogin) {
const res = await api.post("/auth/login", { email, password });
localStorage.setItem("token", res.data.access_token);
localStorage.setItem("role", res.data.role);
localStorage.setItem("email", res.data.email);
onAuthSuccess({ email: res.data.email, role: res.data.role });
navigate("/");
} else {
await api.post("/auth/register", { email, password, role });
setMessage("Registration successful! You can now log in.");
setIsLogin(true);
}
} catch (err) {
setError(err.response?.data?.detail || "Something went wrong");
}
};
return (
<div className="min-h-[80vh] flex items-center justify-center px-4">
<div className="w-full max-w-md bg-white rounded-2xl shadow-lg p-8 border border-gray-100">
<h2 className="text-2xl font-bold text-gray-900 text-center mb-6">
{isLogin ? "Welcome Back" : "Create an Account"}
</h2>
{error && (
<div className="mb-4 p-3 rounded-lg bg-red-50 text-red-700 text-sm">
{error}
</div>
)}
{message && (
<div className="mb-4 p-3 rounded-lg bg-green-50 text-green-700 text-sm">
{message}
</div>
)}
<form onSubmit={handleSubmit} className="space-y-4">
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
<input
type="email"
required
value={email}
onChange={(e) => setEmail(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
placeholder="you@example.com"
/>
</div>
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Password</label>
<input
type="password"
required
minLength={6}
value={password}
onChange={(e) => setPassword(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
placeholder="Minimum 6 characters"
/>
</div>
{!isLogin && (
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Account Type</label>
<select
value={role}
onChange={(e) => setRole(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
>
<option value="user">User (Book Tickets)</option>
<option value="admin">Admin (Manage Events)</option>
</select>
</div>
)}
<button
type="submit"
className="w-full py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-lg transition cursor-pointer"
>
{isLogin ? "Log In" : "Sign Up"}
</button>
</form>
<p className="mt-6 text-center text-sm text-gray-600">
{isLogin ? "Don't have an account?" : "Already have an account?"}{" "}
<button
onClick={() => {
setIsLogin(!isLogin);
setError("");
setMessage("");
}}
className="text-indigo-600 font-semibold hover:underline cursor-pointer"
>
{isLogin ? "Sign Up" : "Log In"}
</button>
</p>
</div>
</div>
);
}
frontend/src/pages/Dashboard.jsx
Displays upcoming events, search & filter controls, and ticket booking with disabled states for sold-out or past events.
import { useEffect, useState } from "react";
import api from "../api";
export default function Dashboard() {
const [events, setEvents] = useState([]);
const [filters, setFilters] = useState({ name: "", venue: "", category: "", max_price: "" });
const [ticketCounts, setTicketCounts] = useState({});
const [statusMsg, setStatusMsg] = useState({ type: "", text: "" });
const fetchEvents = async (useSearch = false) => {
try {
if (useSearch) {
const params = {};
if (filters.name) params.name = filters.name;
if (filters.venue) params.venue = filters.venue;
if (filters.category) params.category = filters.category;
if (filters.max_price) params.max_price = filters.max_price;
const res = await api.get("/events/search", { params });
setEvents(res.data);
} else {
const res = await api.get("/events");
setEvents(res.data);
}
} catch (err) {
setStatusMsg({ type: "error", text: "Failed to load events." });
}
};
useEffect(() => {
fetchEvents();
}, []);
const handleBook = async (eventId) => {
const tickets = parseInt(ticketCounts[eventId] || 1, 10);
setStatusMsg({ type: "", text: "" });
try {
await api.post(`/events/${eventId}/book`, { tickets });
setStatusMsg({ type: "success", text: `Successfully booked ${tickets} ticket(s)!` });
fetchEvents();
} catch (err) {
setStatusMsg({
type: "error",
text: err.response?.data?.detail || "Booking failed",
});
}
};
const handleReset = () => {
setFilters({ name: "", venue: "", category: "", max_price: "" });
   
14 of 26 13-12-2026, 19:50
fetchEvents(false);
};
return (
<div className="max-w-6xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">Upcoming Events</h1>
{/* Search & Filter Bar */}
<div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 mb-6 grid grid-cols-1 md:grid-cols-5 gap-3">
<input
type="text"
placeholder="Search name..."
value={filters.name}
onChange={(e) => setFilters({ ...filters, name: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
type="text"
placeholder="Venue..."
value={filters.venue}
onChange={(e) => setFilters({ ...filters, venue: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<select
value={filters.category}
onChange={(e) => setFilters({ ...filters, category: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
>
<option value="">All Categories</option>
<option value="concert">Concert</option>
<option value="conference">Conference</option>
<option value="sports">Sports</option>
<option value="theatre">Theatre</option>
</select>
<input
type="number"
placeholder="Max price (₹)"
value={filters.max_price}
onChange={(e) => setFilters({ ...filters, max_price: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<div className="flex gap-2">
<button
onClick={() => fetchEvents(true)}
className="flex-1 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium py-2 rounded-lg cursor-pointer"
>
Search
</button>
<button
onClick={handleReset}
className="px-3 bg-gray-100 hover:bg-gray-200 text-gray-700 text-sm rounded-lg cursor-pointer"
>
Reset
</button>
</div>
</div>
{statusMsg.text && (
<div
className={`mb-6 p-3 rounded-lg text-sm ${
statusMsg.type === "success"
? "bg-green-50 text-green-700"
: "bg-red-50 text-red-700"
}`}
>
{statusMsg.text}
</div>
)}
{events.length === 0 ? (
<p className="text-gray-500 text-center py-12">No upcoming events found.</p>
) : (
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{events.map((ev) => {
const isPast = new Date(ev.date_time + "Z") <= new Date();
const isSoldOut = ev.seats_available <= 0;
const disabled = isPast || isSoldOut;
return (
<div
key={ev.id}
className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex flex-col justify-between"
>
<div>
<div className="flex justify-between items-start mb-2">
<span className="text-xs font-semibold uppercase px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700">
{ev.category}
</span>
<span className="text-xs text-gray-400 font-mono">{ev.event_code}</span>
</div>
<h3 className="text-lg font-bold text-gray-900 mb-1">{ev.name}</h3>
<p className="text-sm text-gray-600 mb-1"> {ev.venue}</p>
<p className="text-sm text-gray-600 mb-3">
{new Date(ev.date_time + "Z").toLocaleString()}
</p>
</div>
<div className="pt-4 border-t border-gray-100">
<div className="flex justify-between items-center mb-3">
<span className="text-lg font-bold text-gray-900">₹{ev.ticket_price}</span>
<span
className={`text-sm font-medium ${
isSoldOut ? "text-red-600" : "text-green-600"
}`}
>
{isSoldOut ? "Sold Out" : `${ev.seats_available} seats left`}
</span>
</div>
<div className="flex gap-2">
<input
type="number"
min={1}
max={ev.seats_available || 1}
disabled={disabled}
value={ticketCounts[ev.id] || 1}
onChange={(e) =>
setTicketCounts({ ...ticketCounts, [ev.id]: e.target.value })
}
className="w-20 px-2 py-2 border rounded-lg text-sm text-center disabled:bg-gray-100"
/>
<button
disabled={disabled}
onClick={() => handleBook(ev.id)}
className="flex-1 py-2 rounded-lg text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed cursor-pointer transition"
>
{isPast ? "Started" : isSoldOut ? "Sold Out" : "Book Now"}
</button>
</div>
</div>
</div>
);
})}
</div>
)}
</div>
);
}
frontend/src/pages/MyBookings.jsx
Lists the logged-in user's bookings with a Cancel button for active, upcoming bookings.
import { useEffect, useState } from "react";
import api from "../api";
export default function MyBookings() {
const [bookings, setBookings] = useState([]);
const [msg, setMsg] = useState("");
const fetchBookings = async () => {
try {
const res = await api.get("/bookings/me");
setBookings(res.data);
} catch {
setMsg("Failed to load bookings.");
}
};
useEffect(() => {
fetchBookings();
}, []);
const handleCancel = async (bookingId) => {
setMsg("");
try {
await api.post(`/bookings/${bookingId}/cancel`);
setMsg("Booking cancelled and seats returned.");
fetchBookings();
} catch (err) {
setMsg(err.response?.data?.detail || "Could not cancel booking.");
}
};
return (
<div className="max-w-4xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">My Bookings</h1>
{msg && (
<div className="mb-4 p-3 rounded-lg bg-indigo-50 text-indigo-800 text-sm">
{msg}
</div>
)}
   
15 of 26 13-12-2026, 19:50
{bookings.length === 0 ? (
<p className="text-gray-500 text-center py-12">You have not booked any tickets yet.</p>
) : (
<div className="space-y-4">
{bookings.map((b) => {
const eventStarted = b.event && new Date(b.event.date_time + "Z") <= new Date();
const canCancel = b.status === "confirmed" && !eventStarted;
return (
<div
key={b.id}
className="bg-white p-5 rounded-xl shadow-sm border border-gray-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4"
>
<div>
<div className="flex items-center gap-2 mb-1">
<h3 className="text-lg font-bold text-gray-900">
{b.event ? b.event.name : `Event #${b.event_id}`}
</h3>
<span
className={`text-xs font-semibold px-2.5 py-0.5 rounded-full ${
b.status === "confirmed"
? "bg-green-100 text-green-700"
: "bg-red-100 text-red-700"
}`}
>
{b.status}
</span>
</div>
<p className="text-sm text-gray-600">
Tickets: <strong>{b.tickets}</strong> • Total: <strong>₹{b.total_price}</strong>
</p>
{b.event && (
<p className="text-xs text-gray-500 mt-1">
{b.event.venue} • {new Date(b.event.date_time + "Z").toLocaleString()}
</p>
)}
</div>
{canCancel && (
<button
onClick={() => handleCancel(b.id)}
className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white text-sm font-semibold rounded-lg cursor-pointer transition"
>
Cancel Booking
</button>
)}
</div>
);
})}
</div>
)}
</div>
);
}
frontend/src/pages/AdminPanel.jsx
Allows Admins to create, edit, delete events, and add seats.
import { useEffect, useState } from "react";
import api from "../api";
const emptyForm = {
event_code: "",
name: "",
venue: "",
category: "concert",
date_time: "",
ticket_price: "",
seats_available: "",
};
export default function AdminPanel() {
const [events, setEvents] = useState([]);
const [form, setForm] = useState(emptyForm);
const [editingId, setEditingId] = useState(null);
const [seatInputs, setSeatInputs] = useState({});
const [msg, setMsg] = useState({ type: "", text: "" });
const fetchAllEvents = async () => {
try {
const res = await api.get("/events/search");
setEvents(res.data);
} catch {
setMsg({ type: "error", text: "Failed to load events" });
}
};
useEffect(() => {
fetchAllEvents();
}, []);
const handleSubmit = async (e) => {
e.preventDefault();
setMsg({ type: "", text: "" });
const payload = {
...form,
ticket_price: parseFloat(form.ticket_price),
seats_available: parseInt(form.seats_available, 10),
date_time: new Date(form.date_time).toISOString(),
};
try {
if (editingId) {
await api.put(`/events/${editingId}`, payload);
setMsg({ type: "success", text: "Event updated!" });
} else {
await api.post("/events", payload);
setMsg({ type: "success", text: "Event created!" });
}
setForm(emptyForm);
setEditingId(null);
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Action failed" });
}
};
const handleEdit = (ev) => {
setEditingId(ev.id);
setForm({
event_code: ev.event_code,
name: ev.name,
venue: ev.venue,
category: ev.category,
date_time: ev.date_time.slice(0, 16),
ticket_price: ev.ticket_price,
seats_available: ev.seats_available,
});
};
const handleDelete = async (id) => {
if (!window.confirm("Delete this event?")) return;
try {
await api.delete(`/events/${id}`);
setMsg({ type: "success", text: "Event deleted." });
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Delete failed" });
}
};
const handleAddSeats = async (id) => {
const seats = parseInt(seatInputs[id] || 0, 10);
if (seats < 1) return;
try {
await api.post(`/events/${id}/add-seats`, { seats });
setMsg({ type: "success", text: `Added ${seats} seats!` });
setSeatInputs({ ...seatInputs, [id]: "" });
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Could not add seats" });
}
};
return (
<div className="max-w-5xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">Admin Event Manager</h1>
{msg.text && (
<div
className={`mb-6 p-3 rounded-lg text-sm ${
msg.type === "success" ? "bg-green-50 text-green-700" : "bg-red-50 text-red-700"
}`}
>
{msg.text}
</div>
)}
{/* Create / Edit Form */}
<form
onSubmit={handleSubmit}
className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 mb-8 grid grid-cols-1 md:grid-cols-2 gap-4"
>
<h2 className="md:col-span-2 text-lg font-bold text-gray-800">
{editingId ? "Edit Event" : "Create New Event"}
</h2>
<input
required
placeholder="Event Code (e.g. CON-001)"
value={form.event_code}
onChange={(e) => setForm({ ...form, event_code: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
   
16 of 26 13-12-2026, 19:50
/>
<input
required
placeholder="Event Name"
value={form.name}
onChange={(e) => setForm({ ...form, name: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
placeholder="Venue"
value={form.venue}
onChange={(e) => setForm({ ...form, venue: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<select
value={form.category}
onChange={(e) => setForm({ ...form, category: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
>
<option value="concert">Concert</option>
<option value="conference">Conference</option>
<option value="sports">Sports</option>
<option value="theatre">Theatre</option>
</select>
<input
required
type="datetime-local"
value={form.date_time}
onChange={(e) => setForm({ ...form, date_time: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
type="number"
min="0"
step="0.01"
placeholder="Ticket Price (₹)"
value={form.ticket_price}
onChange={(e) => setForm({ ...form, ticket_price: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
type="number"
min="0"
placeholder="Seats Available"
value={form.seats_available}
onChange={(e) => setForm({ ...form, seats_available: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<div className="md:col-span-2 flex gap-3">
<button
type="submit"
className="px-6 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-lg text-sm cursor-pointer"
>
{editingId ? "Update Event" : "Add Event"}
</button>
{editingId && (
<button
type="button"
onClick={() => {
setEditingId(null);
setForm(emptyForm);
}}
className="px-4 py-2 bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-lg text-sm cursor-pointer"
>
Cancel Edit
</button>
)}
</div>
</form>
{/* Manage Existing Events */}
<div className="space-y-3">
{events.map((ev) => (
<div
key={ev.id}
className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex flex-col md:flex-row md:items-center justify-between gap-4"
>
<div>
<h3 className="font-bold text-gray-900">
{ev.name} <span className="text-xs font-mono text-gray-400">({ev.event_code})</span>
</h3>
<p className="text-sm text-gray-600">
{ev.venue} • ₹{ev.ticket_price} • <strong>{ev.seats_available} seats</strong>
</p>
</div>
<div className="flex flex-wrap items-center gap-2">
<input
type="number"
min="1"
placeholder="+Seats"
value={seatInputs[ev.id] || ""}
onChange={(e) => setSeatInputs({ ...seatInputs, [ev.id]: e.target.value })}
className="w-20 px-2 py-1.5 border rounded-lg text-sm"
/>
<button
onClick={() => handleAddSeats(ev.id)}
className="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Add Seats
</button>
<button
onClick={() => handleEdit(ev)}
className="px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Edit
</button>
<button
onClick={() => handleDelete(ev.id)}
className="px-3 py-1.5 bg-red-600 hover:bg-red-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Delete
</button>
</div>
</div>
))}
</div>
</div>
);
}
frontend/src/App.jsx
Connects all pages with a responsive Navbar and route protection.
import { useState } from "react";
import { BrowserRouter, Routes, Route, Link, Navigate } from "react-router-dom";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import MyBookings from "./pages/MyBookings";
import AdminPanel from "./pages/AdminPanel";
export default function App() {
const [user, setUser] = useState(() => {
const token = localStorage.getItem("token");
const email = localStorage.getItem("email");
const role = localStorage.getItem("role");
return token ? { email, role } : null;
});
const handleLogout = () => {
localStorage.clear();
setUser(null);
};
return (
<BrowserRouter>
<div className="min-h-screen bg-gray-50">
<nav className="bg-white border-b border-gray-200 px-6 py-3 flex items-center justify-between">
<Link to="/" className="text-xl font-bold text-indigo-600">
EventBook
</Link>
<div className="flex items-center gap-5 text-sm font-medium">
{user ? (
<>
<Link to="/" className="text-gray-700 hover:text-indigo-600">
Events
</Link>
<Link to="/bookings" className="text-gray-700 hover:text-indigo-600">
My Bookings
</Link>
{user.role === "admin" && (
<Link to="/admin" className="text-gray-700 hover:text-indigo-600">
Admin Panel
</Link>
)}
<span className="text-xs text-gray-400 hidden sm:inline">
{user.email} ({user.role})
</span>
<button
onClick={handleLogout}
className="px-3 py-1.5 bg-gray-100 hover:bg-gray-200 text-gray-800 rounded-lg cursor-pointer"
>
Logout
</button>
</>
) : (
<Link
to="/auth"
   
17 of 26 13-12-2026, 19:50
className="px-4 py-1.5 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700"
>
Login / Register
</Link>
)}
</div>
</nav>
<Routes>
<Route
path="/auth"
element={user ? <Navigate to="/" /> : <AuthPage onAuthSuccess={setUser} />}
/>
<Route
path="/"
element={user ? <Dashboard /> : <Navigate to="/auth" />}
/>
<Route
path="/bookings"
element={user ? <MyBookings /> : <Navigate to="/auth" />}
/>
<Route
path="/admin"
element={
user && user.role === "admin" ? <AdminPanel /> : <Navigate to="/" />
}
/>
</Routes>
</div>
</BrowserRouter>
);
}
3. Run & Test Your Full-Stack App
You'll need two terminals open:
1. Terminal 1 (Backend) — inside D:\event-ticket-booking-system\backend (with venv activated):
uvicorn app.main:app --reload
2. Terminal 2 (Frontend) — inside D:\event-ticket-booking-system\frontend:
npm run dev
Open http://localhost:5173 in your browser!
• Sign up as an Admin, log in, go to Admin Panel, and create 2–3 events.
• Test booking tickets on Events, cancelling on My Bookings, and take screenshots for your README.md.
Once it works, commit your frontend from the project root (D:\event-ticket-booking-system):
git add .
git commit -m "feat: build React and Tailwind frontend for events, bookings, and admin panel`n`nUsed Gemini to scaffold the Vite React frontend, Tailwind styling, auth flow, event search, booking, and admin management pages.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Let me know once your app is running and we'll finish Phase 6: README.md, prompts/ folder, and pushing to GitHub!
User prompt: npm ERR! code EJSONPARSE npm ERR! path D:\event-ticket-booking-system\frontend/package.json npm ERR! JSON.parse Unexpected end of JSON input while parsing empty string npm ERR! JSON.parse Failed to parse JSON data. npm ERR! JSON.parse Note: package.json must be actual JSON, not just JavaScript. npm ERR! A complete
log of this run can be found in: C:\Users\admin\AppData\Local\npm-cache\_logs\2026-12-13T13_36_10_263Z-debug-0.log (venv) PS D:\event-ticket-booking-system\frontend>
Response: Your frontend/package.json file is currently empty, which is why npm couldn't read it.
Open frontend/package.json, paste this into it, and save (Ctrl + S):
{
"name": "frontend",
"private": true,
"version": "0.0.0",
"type": "module",
"scripts": {
"dev": "vite",
"build": "vite build",
"preview": "vite preview"
},
"dependencies": {
"axios": "^1.7.7",
"react": "^18.3.1",
"react-dom": "^18.3.1",
"react-router-dom": "^6.26.2"
},
"devDependencies": {
"@tailwindcss/vite": "^4.0.0",
"@vitejs/plugin-react": "^4.3.2",
"tailwindcss": "^4.0.0",
"vite": "^6.0.0"
}
}
Then run this from inside D:\event-ticket-booking-system\frontend:
npm install
npm run dev
(Also make sure you have frontend/index.html and frontend/src/main.jsx—if Vite didn't generate them, let me know and I'll drop both right here.)
User prompt: venv) PS D:\event-ticket-booking-system\frontend> npm run dev > frontend@0.0.0 dev > vite VITE v6.4.6 ready in 644 ms
➜ Local: http://localhost:5173/
➜ Network: use --host to expose
➜ press h + enter to show help
Response: Your frontend is live at http://localhost:5173/. Make sure your backend is also running in a second terminal (uvicorn app.main:app --reload inside backend/), test the full flow in your browser (Register as Admin → Create Events → Book Tickets → Cancel Booking), and take 3–4 screenshots.
Here is Phase 6: Final Deliverables & Uploading to GitHub.
1. Save Your Screenshots & Raw AI Chat Logs
1. Screenshots: Create a screenshots/ folder in your project root (D:\event-ticket-booking-system\screenshots) and save your screenshots there (e.g., login.png, dashboard.png, bookings.png, admin.png).
2. Mandatory prompts/ folder: Export or copy-paste this entire, unedited Gemini conversation into D:\event-ticket-booking-system\prompts\gemini-chat.txt (or .md). Do not summarize or edit it—Incubyte strictly checks for raw logs.
2. Create README.md (at Project Root)
Create D:\event-ticket-booking-system\README.md and paste this template (update the screenshot filenames if yours differ):
# Event Ticket Booking System
A full-stack Event Ticket Booking System built using **FastAPI**, **SQLAlchemy**, **SQLite**, **React**, and **Tailwind CSS**, developed following Test-Driven Development (TDD) principles.
## Features
- **Authentication:** User registration and login with JWT token-based authentication and role-based access (`user` and `admin`).
- **Event Management (Admin):** Create, update, delete events, and add seats. Enforces unique event codes.
- **Event Discovery:** View all upcoming events and search/filter by name, venue, category, date range, and price range.
- **Ticket Booking & Cancellation:** Book tickets with real-time seat deduction, prevent booking past/sold-out events, view personal bookings, and cancel upcoming bookings to automatically restore seats.
## Tech Stack
- **Backend:** Python, FastAPI, SQLAlchemy, SQLite, Pytest, JWT (`python-jose`), `passlib[bcrypt]`
- **Frontend:** React (Vite), Tailwind CSS, Axios, React Router
---
## Local Setup & Running the Project
### 1. Backend Setup
```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
The backend API runs at http://127.0.0.1:8000 (Swagger docs at http://127.0.0.1:8000/docs).
2. Frontend Setup
Open a new terminal:
cd frontend
npm install
npm run dev
The frontend runs at http://localhost:5173.
Test Report
Run the backend test suite from the backend/ directory:
python -m pytest -v
Results:
• tests/test_events.py: 6 passed (admin event creation, role restriction, unique event code validation, upcoming event filtering, search filters, update/delete)
• tests/test_bookings.py: 6 passed (ticket booking & seat deduction, invalid/over-limit ticket rejection, past event rejection, admin add-seats, personal bookings view, cancellation & seat restoration)
• Total: 12 passed, 0 failed.
Screenshots
(Add your captured screenshots inside the screenshots/ folder)
• Login / Register: screenshots/login.png
• Events Dashboard & Search: screenshots/dashboard.png
• My Bookings: screenshots/bookings.png
• Admin Panel: screenshots/admin.png
   
18 of 26 13-12-2026, 19:50
My AI Usage
• AI Tool Used: Google Gemini
• How I Used It:
◦ Planned the project architecture, database schema (User, Event, Booking), and REST API structure.
◦ Followed a Red-Green TDD workflow by using Gemini to draft initial pytest test cases for authentication, event CRUD, and booking business rules before implementing the FastAPI routes.
◦ Debugged Windows PowerShell Git commit formatting, Python package import paths, and Vite/Tailwind configuration issues.
◦ Scaffolded the React + Tailwind CSS frontend pages (AuthPage, Dashboard, MyBookings, AdminPanel) and Axios JWT interceptor.
• Reflection: Using Gemini sped up boilerplate generation and helped catch edge cases early (such as timezone-naive vs. timezone-aware datetime comparisons and double-cancellation prevention), allowing me to focus on verifying business rules, testing, and clean integration between the frontend and backend.
---
## 3. Final Commit & Upload to GitHub
From your project root (`D:\event-ticket-booking-system`), commit your frontend, `README.md`, `screenshots/`, and `prompts/`:
```powershell
git add .
git commit -m "docs: add README, test report, screenshots, and raw AI prompts`n`nUsed Gemini to draft the README documentation and finalize the frontend integration.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Option 1: Push to a Public GitHub Repository
1. Go to GitHub and create a new Public repository named event-ticket-booking-system (leave "Add a README" and ".gitignore" unchecked).
2. Run these two commands in PowerShell from D:\event-ticket-booking-system (replace <your-username> with your GitHub username, e.g., 27Devanshu):
git remote add origin https://github.com/<your-username>/event-ticket-booking-system.git
git push -u origin main
3. Open your GitHub repo URL in the browser to confirm all files (backend/, frontend/, prompts/, README.md) and your commit history with Co-authored-by are visible.
Option 2: Submit as a Git Bundle (If Keeping Repo Private)
If you prefer to submit a .bundle file instead of a public repo, run:
git bundle create Devanshu-Trivedi.bundle --all
git bundle verify Devanshu-Trivedi.bundle
Once it says the bundle is okay, upload that .bundle file to the assessment portal.
Let me know if you hit any snag while pushing to GitHub!
Response: That 404 Not Found error from Vite means frontend/index.html is missing (since package.json was empty earlier, Vite's starter files weren't generated).
Create these two files and save them (Ctrl + S):
1. frontend/index.html
<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>EventBook - Event Ticket Booking</title>
</head>
<body>
<div id="root"></div>
<script type="module" src="/src/main.jsx"></script>
</body>
</html>
2. frontend/src/main.jsx
(Create this file too if it doesn't exist yet)
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
createRoot(document.getElementById('root')).render(
<StrictMode>
<App />
</StrictMode>,
)
Once both files are saved, just refresh http://localhost:5173/ in  —you should see the EventBook Login / Register page!
Response: That error means index.css is missing inside frontend/src/.
1. Create a new file at frontend/src/index.css.
2. Paste this single line into it and save (Ctrl + S):
@import "tailwindcss";
3. Refresh http://localhost:5173/ in your browser.
Your EventBook app should load right away!
Response: That error means App.jsx is either not created yet or was saved outside the frontend/src/ folder.
Create frontend/src/App.jsx, paste the code below into it, and save (Ctrl + S):
import { useState } from "react";
import { BrowserRouter, Routes, Route, Link, Navigate } from "react-router-dom";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import MyBookings from "./pages/MyBookings";
import AdminPanel from "./pages/AdminPanel";
export default function App() {
const [user, setUser] = useState(() => {
const token = localStorage.getItem("token");
const email = localStorage.getItem("email");
const role = localStorage.getItem("role");
return token ? { email, role } : null;
});
const handleLogout = () => {
localStorage.clear();
setUser(null);
};
return (
<BrowserRouter>
<div className="min-h-screen bg-gray-50">
<nav className="bg-white border-b border-gray-200 px-6 py-3 flex items-center justify-between">
<Link to="/" className="text-xl font-bold text-indigo-600">
EventBook
</Link>
<div className="flex items-center gap-5 text-sm font-medium">
{user ? (
<>
<Link to="/" className="text-gray-700 hover:text-indigo-600">
Events
</Link>
<Link to="/bookings" className="text-gray-700 hover:text-indigo-600">
My Bookings
</Link>
{user.role === "admin" && (
<Link to="/admin" className="text-gray-700 hover:text-indigo-600">
Admin Panel
</Link>
)}
<span className="text-xs text-gray-400 hidden sm:inline">
{user.email} ({user.role})
</span>
<button
onClick={handleLogout}
className="px-3 py-1.5 bg-gray-100 hover:bg-gray-200 text-gray-800 rounded-lg cursor-pointer"
>
Logout
</button>
</>
) : (
<Link
to="/auth"
className="px-4 py-1.5 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700"
>
Login / Register
</Link>
)}
</div>
</nav>
<Routes>
<Route
path="/auth"
element={user ? <Navigate to="/" /> : <AuthPage onAuthSuccess={setUser} />}
/>
<Route
path="/"
element={user ? <Dashboard /> : <Navigate to="/auth" />}
/>
<Route
path="/bookings"
element={user ? <MyBookings /> : <Navigate to="/auth" />}
/>
<Route
path="/admin"
element={
   
19 of 26 13-12-2026, 19:50
user && user.role === "admin" ? <AdminPanel /> : <Navigate to="/" />
}
/>
</Routes>
</div>
</BrowserRouter>
);
}
Quick Folder Check (To Prevent the Next Import Error)
Before refreshing your browser, verify in VS Code's Explorer that your frontend/ folder matches this exact layout (all code for these files is in the Phase 5 message above):
frontend/
├── index.html
├── package.json
├── vite.config.js
└── src/
├── api.js
├── App.jsx
├── index.css
├── main.jsx
└── pages/
├── AdminPanel.jsx
├── AuthPage.jsx
├── Dashboard.jsx
└── MyBookings.jsx
Once all of those files are in place and saved, refresh http://localhost:5173/ and the login screen will appear.
User prompt: can u give me codes for pages folder
Response: Create these four files inside frontend/src/pages/ (and make sure frontend/src/api.js is saved as well, since all four pages import it).
1. frontend/src/api.js
(Verify this file exists in frontend/src/ before saving the pages)
import axios from "axios";
const api = axios.create({
baseURL: "http://127.0.0.1:8000/api",
});
api.interceptors.request.use((config) => {
const token = localStorage.getItem("token");
if (token) {
config.headers.Authorization = `Bearer ${token}`;
}
return config;
});
export default api;
2. frontend/src/pages/AuthPage.jsx
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api";
export default function AuthPage({ onAuthSuccess }) {
const [isLogin, setIsLogin] = useState(true);
const [email, setEmail] = useState("");
const [password, setPassword] = useState("");
const [role, setRole] = useState("user");
const [error, setError] = useState("");
const [message, setMessage] = useState("");
const navigate = useNavigate();
const handleSubmit = async (e) => {
e.preventDefault();
setError("");
setMessage("");
try {
if (isLogin) {
const res = await api.post("/auth/login", { email, password });
localStorage.setItem("token", res.data.access_token);
localStorage.setItem("role", res.data.role);
localStorage.setItem("email", res.data.email);
onAuthSuccess({ email: res.data.email, role: res.data.role });
navigate("/");
} else {
await api.post("/auth/register", { email, password, role });
setMessage("Registration successful! You can now log in.");
setIsLogin(true);
}
} catch (err) {
setError(err.response?.data?.detail || "Something went wrong");
}
};
return (
<div className="min-h-[80vh] flex items-center justify-center px-4">
<div className="w-full max-w-md bg-white rounded-2xl shadow-lg p-8 border border-gray-100">
<h2 className="text-2xl font-bold text-gray-900 text-center mb-6">
{isLogin ? "Welcome Back" : "Create an Account"}
</h2>
{error && (
<div className="mb-4 p-3 rounded-lg bg-red-50 text-red-700 text-sm">
{error}
</div>
)}
{message && (
<div className="mb-4 p-3 rounded-lg bg-green-50 text-green-700 text-sm">
{message}
</div>
)}
<form onSubmit={handleSubmit} className="space-y-4">
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
<input
type="email"
required
value={email}
onChange={(e) => setEmail(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
placeholder="you@example.com"
/>
</div>
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Password</label>
<input
type="password"
required
minLength={6}
value={password}
onChange={(e) => setPassword(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
placeholder="Minimum 6 characters"
/>
</div>
{!isLogin && (
<div>
<label className="block text-sm font-medium text-gray-700 mb-1">Account Type</label>
<select
value={role}
onChange={(e) => setRole(e.target.value)}
className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
>
<option value="user">User (Book Tickets)</option>
<option value="admin">Admin (Manage Events)</option>
</select>
</div>
)}
<button
type="submit"
className="w-full py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-lg transition cursor-pointer"
>
{isLogin ? "Log In" : "Sign Up"}
</button>
</form>
<p className="mt-6 text-center text-sm text-gray-600">
{isLogin ? "Don't have an account?" : "Already have an account?"}{" "}
<button
onClick={() => {
setIsLogin(!isLogin);
setError("");
setMessage("");
}}
className="text-indigo-600 font-semibold hover:underline cursor-pointer"
>
{isLogin ? "Sign Up" : "Log In"}
</button>
</p>
</div>
</div>
);
}
3. frontend/src/pages/Dashboard.jsx
import { useEffect, useState } from "react";
import api from "../api";
export default function Dashboard() {
   
20 of 26 13-12-2026, 19:50
const [events, setEvents] = useState([]);
const [filters, setFilters] = useState({ name: "", venue: "", category: "", max_price: "" });
const [ticketCounts, setTicketCounts] = useState({});
const [statusMsg, setStatusMsg] = useState({ type: "", text: "" });
const fetchEvents = async (useSearch = false) => {
try {
if (useSearch) {
const params = {};
if (filters.name) params.name = filters.name;
if (filters.venue) params.venue = filters.venue;
if (filters.category) params.category = filters.category;
if (filters.max_price) params.max_price = filters.max_price;
const res = await api.get("/events/search", { params });
setEvents(res.data);
} else {
const res = await api.get("/events");
setEvents(res.data);
}
} catch {
setStatusMsg({ type: "error", text: "Failed to load events." });
}
};
useEffect(() => {
fetchEvents();
}, []);
const handleBook = async (eventId) => {
const tickets = parseInt(ticketCounts[eventId] || 1, 10);
setStatusMsg({ type: "", text: "" });
try {
await api.post(`/events/${eventId}/book`, { tickets });
setStatusMsg({ type: "success", text: `Successfully booked ${tickets} ticket(s)!` });
fetchEvents();
} catch (err) {
setStatusMsg({
type: "error",
text: err.response?.data?.detail || "Booking failed",
});
}
};
const handleReset = () => {
setFilters({ name: "", venue: "", category: "", max_price: "" });
fetchEvents(false);
};
return (
<div className="max-w-6xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">Upcoming Events</h1>
{/* Search & Filter Bar */}
<div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 mb-6 grid grid-cols-1 md:grid-cols-5 gap-3">
<input
type="text"
placeholder="Search name..."
value={filters.name}
onChange={(e) => setFilters({ ...filters, name: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
type="text"
placeholder="Venue..."
value={filters.venue}
onChange={(e) => setFilters({ ...filters, venue: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<select
value={filters.category}
onChange={(e) => setFilters({ ...filters, category: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
>
<option value="">All Categories</option>
<option value="concert">Concert</option>
<option value="conference">Conference</option>
<option value="sports">Sports</option>
<option value="theatre">Theatre</option>
</select>
<input
type="number"
placeholder="Max price (₹)"
value={filters.max_price}
onChange={(e) => setFilters({ ...filters, max_price: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<div className="flex gap-2">
<button
onClick={() => fetchEvents(true)}
className="flex-1 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium py-2 rounded-lg cursor-pointer"
>
Search
</button>
<button
onClick={handleReset}
className="px-3 bg-gray-100 hover:bg-gray-200 text-gray-700 text-sm rounded-lg cursor-pointer"
>
Reset
</button>
</div>
</div>
{statusMsg.text && (
<div
className={`mb-6 p-3 rounded-lg text-sm ${
statusMsg.type === "success"
? "bg-green-50 text-green-700"
: "bg-red-50 text-red-700"
}`}
>
{statusMsg.text}
</div>
)}
{events.length === 0 ? (
<p className="text-gray-500 text-center py-12">No upcoming events found.</p>
) : (
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{events.map((ev) => {
const isPast = new Date(ev.date_time + "Z") <= new Date();
const isSoldOut = ev.seats_available <= 0;
const disabled = isPast || isSoldOut;
return (
<div
key={ev.id}
className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex flex-col justify-between"
>
<div>
<div className="flex justify-between items-start mb-2">
<span className="text-xs font-semibold uppercase px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700">
{ev.category}
</span>
<span className="text-xs text-gray-400 font-mono">{ev.event_code}</span>
</div>
<h3 className="text-lg font-bold text-gray-900 mb-1">{ev.name}</h3>
<p className="text-sm text-gray-600 mb-1"> {ev.venue}</p>
<p className="text-sm text-gray-600 mb-3">
{new Date(ev.date_time + "Z").toLocaleString()}
</p>
</div>
<div className="pt-4 border-t border-gray-100">
<div className="flex justify-between items-center mb-3">
<span className="text-lg font-bold text-gray-900">₹{ev.ticket_price}</span>
<span
className={`text-sm font-medium ${
isSoldOut ? "text-red-600" : "text-green-600"
}`}
>
{isSoldOut ? "Sold Out" : `${ev.seats_available} seats left`}
</span>
</div>
<div className="flex gap-2">
<input
type="number"
min={1}
max={ev.seats_available || 1}
disabled={disabled}
value={ticketCounts[ev.id] || 1}
onChange={(e) =>
setTicketCounts({ ...ticketCounts, [ev.id]: e.target.value })
}
className="w-20 px-2 py-2 border rounded-lg text-sm text-center disabled:bg-gray-100"
/>
<button
disabled={disabled}
onClick={() => handleBook(ev.id)}
className="flex-1 py-2 rounded-lg text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed cursor-pointer transition"
>
{isPast ? "Started" : isSoldOut ? "Sold Out" : "Book Now"}
</button>
</div>
</div>
</div>
);
})}
</div>
)}
</div>
);
}
   
21 of 26 13-12-2026, 19:50
4. frontend/src/pages/MyBookings.jsx
import { useEffect, useState } from "react";
import api from "../api";
export default function MyBookings() {
const [bookings, setBookings] = useState([]);
const [msg, setMsg] = useState("");
const fetchBookings = async () => {
try {
const res = await api.get("/bookings/me");
setBookings(res.data);
} catch {
setMsg("Failed to load bookings.");
}
};
useEffect(() => {
fetchBookings();
}, []);
const handleCancel = async (bookingId) => {
setMsg("");
try {
await api.post(`/bookings/${bookingId}/cancel`);
setMsg("Booking cancelled and seats returned.");
fetchBookings();
} catch (err) {
setMsg(err.response?.data?.detail || "Could not cancel booking.");
}
};
return (
<div className="max-w-4xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">My Bookings</h1>
{msg && (
<div className="mb-4 p-3 rounded-lg bg-indigo-50 text-indigo-800 text-sm">
{msg}
</div>
)}
{bookings.length === 0 ? (
<p className="text-gray-500 text-center py-12">You have not booked any tickets yet.</p>
) : (
<div className="space-y-4">
{bookings.map((b) => {
const eventStarted = b.event && new Date(b.event.date_time + "Z") <= new Date();
const canCancel = b.status === "confirmed" && !eventStarted;
return (
<div
key={b.id}
className="bg-white p-5 rounded-xl shadow-sm border border-gray-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4"
>
<div>
<div className="flex items-center gap-2 mb-1">
<h3 className="text-lg font-bold text-gray-900">
{b.event ? b.event.name : `Event #${b.event_id}`}
</h3>
<span
className={`text-xs font-semibold px-2.5 py-0.5 rounded-full ${
b.status === "confirmed"
? "bg-green-100 text-green-700"
: "bg-red-100 text-red-700"
}`}
>
{b.status}
</span>
</div>
<p className="text-sm text-gray-600">
Tickets: <strong>{b.tickets}</strong> • Total: <strong>₹{b.total_price}</strong>
</p>
{b.event && (
<p className="text-xs text-gray-500 mt-1">
{b.event.venue} • {new Date(b.event.date_time + "Z").toLocaleString()}
</p>
)}
</div>
{canCancel && (
<button
onClick={() => handleCancel(b.id)}
className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white text-sm font-semibold rounded-lg cursor-pointer transition"
>
Cancel Booking
</button>
)}
</div>
);
})}
</div>
)}
</div>
);
}
5. frontend/src/pages/AdminPanel.jsx
import { useEffect, useState } from "react";
import api from "../api";
const emptyForm = {
event_code: "",
name: "",
venue: "",
category: "concert",
date_time: "",
ticket_price: "",
seats_available: "",
};
export default function AdminPanel() {
const [events, setEvents] = useState([]);
const [form, setForm] = useState(emptyForm);
const [editingId, setEditingId] = useState(null);
const [seatInputs, setSeatInputs] = useState({});
const [msg, setMsg] = useState({ type: "", text: "" });
const fetchAllEvents = async () => {
try {
const res = await api.get("/events/search");
setEvents(res.data);
} catch {
setMsg({ type: "error", text: "Failed to load events" });
}
};
useEffect(() => {
fetchAllEvents();
}, []);
const handleSubmit = async (e) => {
e.preventDefault();
setMsg({ type: "", text: "" });
const payload = {
...form,
ticket_price: parseFloat(form.ticket_price),
seats_available: parseInt(form.seats_available, 10),
date_time: new Date(form.date_time).toISOString(),
};
try {
if (editingId) {
await api.put(`/events/${editingId}`, payload);
setMsg({ type: "success", text: "Event updated!" });
} else {
await api.post("/events", payload);
setMsg({ type: "success", text: "Event created!" });
}
setForm(emptyForm);
setEditingId(null);
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Action failed" });
}
};
const handleEdit = (ev) => {
setEditingId(ev.id);
setForm({
event_code: ev.event_code,
name: ev.name,
venue: ev.venue,
category: ev.category,
date_time: ev.date_time.slice(0, 16),
ticket_price: ev.ticket_price,
seats_available: ev.seats_available,
});
};
const handleDelete = async (id) => {
if (!window.confirm("Delete this event?")) return;
try {
await api.delete(`/events/${id}`);
setMsg({ type: "success", text: "Event deleted." });
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Delete failed" });
}
};
const handleAddSeats = async (id) => {
   
22 of 26 13-12-2026, 19:50
const seats = parseInt(seatInputs[id] || 0, 10);
if (seats < 1) return;
try {
await api.post(`/events/${id}/add-seats`, { seats });
setMsg({ type: "success", text: `Added ${seats} seats!` });
setSeatInputs({ ...seatInputs, [id]: "" });
fetchAllEvents();
} catch (err) {
setMsg({ type: "error", text: err.response?.data?.detail || "Could not add seats" });
}
};
return (
<div className="max-w-5xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">Admin Event Manager</h1>
{msg.text && (
<div
className={`mb-6 p-3 rounded-lg text-sm ${
msg.type === "success" ? "bg-green-50 text-green-700" : "bg-red-50 text-red-700"
}`}
>
{msg.text}
</div>
)}
{/* Create / Edit Form */}
<form
onSubmit={handleSubmit}
className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 mb-8 grid grid-cols-1 md:grid-cols-2 gap-4"
>
<h2 className="md:col-span-2 text-lg font-bold text-gray-800">
{editingId ? "Edit Event" : "Create New Event"}
</h2>
<input
required
placeholder="Event Code (e.g. CON-001)"
value={form.event_code}
onChange={(e) => setForm({ ...form, event_code: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
placeholder="Event Name"
value={form.name}
onChange={(e) => setForm({ ...form, name: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
placeholder="Venue"
value={form.venue}
onChange={(e) => setForm({ ...form, venue: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<select
value={form.category}
onChange={(e) => setForm({ ...form, category: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
>
<option value="concert">Concert</option>
<option value="conference">Conference</option>
<option value="sports">Sports</option>
<option value="theatre">Theatre</option>
</select>
<input
required
type="datetime-local"
value={form.date_time}
onChange={(e) => setForm({ ...form, date_time: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
type="number"
min="0"
step="0.01"
placeholder="Ticket Price (₹)"
value={form.ticket_price}
onChange={(e) => setForm({ ...form, ticket_price: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
required
type="number"
min="0"
placeholder="Seats Available"
value={form.seats_available}
onChange={(e) => setForm({ ...form, seats_available: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<div className="md:col-span-2 flex gap-3">
<button
type="submit"
className="px-6 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-lg text-sm cursor-pointer"
>
{editingId ? "Update Event" : "Add Event"}
</button>
{editingId && (
<button
type="button"
onClick={() => {
setEditingId(null);
setForm(emptyForm);
}}
className="px-4 py-2 bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-lg text-sm cursor-pointer"
>
Cancel Edit
</button>
)}
</div>
</form>
{/* Manage Existing Events */}
<div className="space-y-3">
{events.map((ev) => (
<div
key={ev.id}
className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex flex-col md:flex-row md:items-center justify-between gap-4"
>
<div>
<h3 className="font-bold text-gray-900">
{ev.name} <span className="text-xs font-mono text-gray-400">({ev.event_code})</span>
</h3>
<p className="text-sm text-gray-600">
{ev.venue} • ₹{ev.ticket_price} • <strong>{ev.seats_available} seats</strong>
</p>
</div>
<div className="flex flex-wrap items-center gap-2">
<input
type="number"
min="1"
placeholder="+Seats"
value={seatInputs[ev.id] || ""}
onChange={(e) => setSeatInputs({ ...seatInputs, [ev.id]: e.target.value })}
className="w-20 px-2 py-1.5 border rounded-lg text-sm"
/>
<button
onClick={() => handleAddSeats(ev.id)}
className="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Add Seats
</button>
<button
onClick={() => handleEdit(ev)}
className="px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Edit
</button>
<button
onClick={() => handleDelete(ev.id)}
className="px-3 py-1.5 bg-red-600 hover:bg-red-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
>
Delete
</button>
</div>
</div>
))}
</div>
</div>
);
}
Save all files (Ctrl + S) and refresh http://localhost:5173/—the login and registration screen will load immediately.
User prompt: (venv) PS D:\event-ticket-booking-system\frontend> npm run dev > frontend@0.0.0 dev > vite failed to load config from D:\event-ticket-booking-system\frontend\vite.config.js error when starting dev server: Error: config must export or return an object. at loadConfigFromFile (file:///D:/event-ticket-booking-system/frontend/node_modules/vite/dist/node/
chunks/dep-Cohbwjf9.js:49594:13) at async resolveConfig (file:///D:/event-ticket-booking-system/frontend/node_modules/vite/dist/node/chunks/dep-Cohbwjf9.js:49085:24) at async _createServer (file:///D:/event-ticket-booking-system/frontend/node_modules/vite/dist/node/chunks/dep-Cohbwjf9.js:38670:66) at async CAC.<anonymous> (file:///D:/event-ticket-
booking-system/frontend/node_modules/vite/dist/node/cli.js:753:20) (venv) PS D:\event-ticket-booking-system\frontend>
Response: Your frontend/vite.config.js file is empty or wasn't saved with an export default block.
Open frontend/vite.config.js, paste this code into it, and save (Ctrl + S):
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
export default defineConfig({
plugins: [react(), tailwindcss()],
})
   
23 of 26 13-12-2026, 19:50
Then run npm run dev again from D:\event-ticket-booking-system\frontend.
User prompt: okay no login page is coming
Response: (Assuming that was a typo for "now login page is coming" — if you're seeing a blank screen instead, press F12 in your browser, open Console, and paste the red error here.)
Now that the frontend is up, run through this quick end-to-end check and push your project to GitHub.
1. Test the Full Flow & Capture 4 Screenshots
Make sure Terminal 1 is running your FastAPI backend (uvicorn app.main:app --reload inside backend/ with venv active) and Terminal 2 is running npm run dev inside frontend/.
Create D:\event-ticket-booking-system\screenshots and capture these four screens as you test:
1. screenshots/login.png — Sign up with Account Type: Admin (e.g., admin@eventbook.com), then log in.
2. screenshots/admin.png — Go to Admin Panel, create 2–3 upcoming events, and test Add Seats.
3. screenshots/dashboard.png — Go to Events, test the search/category/price filters, and book tickets.
4. screenshots/bookings.png — Go to My Bookings and click Cancel Booking to confirm seats are restored.
2. Verify Final Folder Structure
Before your final commit, check that D:\event-ticket-booking-system contains:
• backend/ (app/, tests/, requirements.txt, pytest.ini)
• frontend/ (src/, index.html, package.json, vite.config.js)
• screenshots/ (login.png, admin.png, dashboard.png, bookings.png)
• prompts/gemini-chat.md (paste the entire, unedited text of this chat session)
• README.md (setup commands, 12/12 pytest report, screenshot links, and the My AI Usage section)
3. Final Commit & Upload to GitHub
From D:\event-ticket-booking-system, run:
git add .
git commit -m "docs: add README, screenshots, and raw AI prompt logs`n`nUsed Gemini to finalize documentation, test report, and frontend verification.`n`n`nCo-authored-by: Gemini <gemini@users.noreply.github.com>"
Then create a new Public repository named event-ticket-booking-system on GitHub (leave "Add a README" and ".gitignore" unchecked) and push:
git remote add origin https://github.com/27Devanshu/event-ticket-booking-system.git
git push -u origin main
(Replace 27Devanshu if your GitHub username is different.)
Let me know once it's pushed or if you hit any error during testing or git push!
User prompt: when i m going to event page login form is coming and when i m not admin ,loging from normal mail i m able to add seat which is admin work so can u explain or is it correct ?
Response: Here is what is happening for both behaviors and whether they are expected:
1. Why the Login Form Appears on the Events Page (/)
Yes, this is expected with the current routing setup. In frontend/src/App.jsx, the home route (/) is protected so only logged-in users can enter the app:
<Route path="/" element={user ? <Dashboard /> : <Navigate to="/auth" />} />
Because user is null before you log in, opening http://localhost:5173/ automatically redirects you to /auth (the Login/Register page).
• If you want guests to view events without logging in first, change that route in App.jsx to <Route path="/" element={<Dashboard/>} /> (users will then only be prompted to log in when they try to book).
2. Why a Normal Email Could See or Use "Add Seats"
No—a regular user (role: "user") should never be able to add seats. Your FastAPI backend already blocks non-admins on POST /api/events/{id}/add-seats with a 403 Forbidden error (which your pytest suite verified).
If you logged in with a regular Gmail/email address and saw Add Seats, it is caused by one of these three things:
1. You selected "Admin" in the dropdown during Sign Up (Most Likely): The app checks the role chosen at registration ("user" vs "admin"), not your email address. If you registered yourname@gmail.com while the dropdown was set to Admin (Manage Events), that account was created with role = "admin".
◦ Check: Look at the top-right navbar next to your email—it displays either (user) or (admin).
2. AdminPanel.jsx code was pasted into Dashboard.jsx: If you see the Admin Event Manager form on the / (Events) page while the navbar says (user), Dashboard.jsx has the AdminPanel code inside it. (If you try clicking Add Seats in that state, the backend will reject it with "Admin privileges required".)
3. Old session in localStorage: If you logged in as an admin earlier and didn't click Logout, the browser's localStorage still holds the previous admin token and role.
Quick Verification Steps
1. Click Logout in the top navbar.
2. Go to Sign Up, enter a fresh email (e.g., normaluser@test.com), keep Account Type set to User (Book Tickets), and register.
3. Log in with that new account:
◦ The top navbar should show normaluser@test.com (user).
◦ Admin Panel should not appear in the navbar.
◦ The Events page (/) should only show event cards with a ticket counter and Book Now button—no Add Seats, Edit, or Delete buttons.
User prompt: but after login i should see the event right but even after login ,form is coming
Response: That happens because frontend/src/pages/Dashboard.jsx currently has the AdminPanel.jsx code pasted inside it—which is why the Create New Event form and Add Seats button appear on the Events page (/) right after you log in, even on a normal user account.
Replace the entire contents of frontend/src/pages/Dashboard.jsx with the code below and save (Ctrl + S):
frontend/src/pages/Dashboard.jsx
import { useEffect, useState } from "react";
import api from "../api";
const parseUtcDate = (dt) => {
if (!dt) return new Date();
return dt.endsWith("Z") || dt.includes("+") ? new Date(dt) : new Date(dt + "Z");
};
export default function Dashboard() {
const [events, setEvents] = useState([]);
const [filters, setFilters] = useState({ name: "", venue: "", category: "", max_price: "" });
const [ticketCounts, setTicketCounts] = useState({});
const [statusMsg, setStatusMsg] = useState({ type: "", text: "" });
const fetchEvents = async (useSearch = false) => {
try {
if (useSearch) {
const params = {};
if (filters.name) params.name = filters.name;
if (filters.venue) params.venue = filters.venue;
if (filters.category) params.category = filters.category;
if (filters.max_price) params.max_price = filters.max_price;
const res = await api.get("/events/search", { params });
setEvents(res.data);
} else {
const res = await api.get("/events");
setEvents(res.data);
}
} catch {
setStatusMsg({ type: "error", text: "Failed to load events. Make sure the backend server is running." });
}
};
useEffect(() => {
fetchEvents();
}, []);
const handleBook = async (eventId) => {
const tickets = parseInt(ticketCounts[eventId] || 1, 10);
setStatusMsg({ type: "", text: "" });
try {
await api.post(`/events/${eventId}/book`, { tickets });
setStatusMsg({ type: "success", text: `Successfully booked ${tickets} ticket(s)!` });
fetchEvents();
} catch (err) {
setStatusMsg({
type: "error",
text: err.response?.data?.detail || "Booking failed",
});
}
};
const handleReset = () => {
setFilters({ name: "", venue: "", category: "", max_price: "" });
fetchEvents(false);
};
return (
<div className="max-w-6xl mx-auto px-4 py-8">
<h1 className="text-3xl font-bold text-gray-900 mb-6">Upcoming Events</h1>
{/* Search & Filter Bar */}
<div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 mb-6 grid grid-cols-1 md:grid-cols-5 gap-3">
<input
type="text"
placeholder="Search name..."
value={filters.name}
onChange={(e) => setFilters({ ...filters, name: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<input
type="text"
placeholder="Venue..."
value={filters.venue}
onChange={(e) => setFilters({ ...filters, venue: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<select
value={filters.category}
   
24 of 26 13-12-2026, 19:50
onChange={(e) => setFilters({ ...filters, category: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
>
<option value="">All Categories</option>
<option value="concert">Concert</option>
<option value="conference">Conference</option>
<option value="sports">Sports</option>
<option value="theatre">Theatre</option>
</select>
<input
type="number"
placeholder="Max price (₹)"
value={filters.max_price}
onChange={(e) => setFilters({ ...filters, max_price: e.target.value })}
className="px-3 py-2 border rounded-lg text-sm"
/>
<div className="flex gap-2">
<button
onClick={() => fetchEvents(true)}
className="flex-1 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium py-2 rounded-lg cursor-pointer"
>
Search
</button>
<button
onClick={handleReset}
className="px-3 bg-gray-100 hover:bg-gray-200 text-gray-700 text-sm rounded-lg cursor-pointer"
>
Reset
</button>
</div>
</div>
{statusMsg.text && (
<div
className={`mb-6 p-3 rounded-lg text-sm ${
statusMsg.type === "success"
? "bg-green-50 text-green-700"
: "bg-red-50 text-red-700"
}`}
>
{statusMsg.text}
</div>
)}
{events.length === 0 ? (
<p className="text-gray-500 text-center py-12">
No upcoming events found. Log in as an Admin and create one in the Admin Panel!
</p>
) : (
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{events.map((ev) => {
const eventDate = parseUtcDate(ev.date_time);
const isPast = eventDate <= new Date();
const isSoldOut = ev.seats_available <= 0;
const disabled = isPast || isSoldOut;
return (
<div
key={ev.id}
className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex flex-col justify-between"
>
<div>
<div className="flex justify-between items-start mb-2">
<span className="text-xs font-semibold uppercase px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700">
{ev.category}
</span>
<span className="text-xs text-gray-400 font-mono">{ev.event_code}</span>
</div>
<h3 className="text-lg font-bold text-gray-900 mb-1">{ev.name}</h3>
<p className="text-sm text-gray-600 mb-1"> {ev.venue}</p>
<p className="text-sm text-gray-600 mb-3">
{eventDate.toLocaleString()}
</p>
</div>
<div className="pt-4 border-t border-gray-100">
<div className="flex justify-between items-center mb-3">
<span className="text-lg font-bold text-gray-900">₹{ev.ticket_price}</span>
<span
className={`text-sm font-medium ${
isSoldOut ? "text-red-600" : "text-green-600"
}`}
>
{isSoldOut ? "Sold Out" : `${ev.seats_available} seats left`}
</span>
</div>
<div className="flex gap-2">
<input
type="number"
min={1}
max={ev.seats_available || 1}
disabled={disabled}
value={ticketCounts[ev.id] || 1}
onChange={(e) =>
setTicketCounts({ ...ticketCounts, [ev.id]: e.target.value })
}
className="w-20 px-2 py-2 border rounded-lg text-sm text-center disabled:bg-gray-100"
/>
<button
disabled={disabled}
onClick={() => handleBook(ev.id)}
className="flex-1 py-2 rounded-lg text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed cursor-pointer transition"
>
{isPast ? "Started" : isSoldOut ? "Sold Out" : "Book Now"}
</button>
</div>
</div>
</div>
);
})}
</div>
)}
</div>
);
}
Verify Both Roles Now
1. As a normal User ((user) in navbar): Refresh http://localhost:5173/. You will now see Upcoming Events, the search bar, and Book Now cards—with no event creation form and no Add Seats button.
2. As an Admin ((admin) in navbar): Click Admin Panel in the top navbar to access the Create/Edit Event form and Add Seats controls.
User prompt: and as a normal user admin panel should i appear right and not able to change or add event
Response: No—as a normal user (role: "user"), the Admin Panel should not appear at all, and a normal user cannot create, edit, delete events, or add seats.
Here is how both layers of your app enforce that rule:
• Frontend (App.jsx & Dashboard.jsx):
◦ Navbar: The Admin Panel link is wrapped in {user.role === "admin" && ...}, so normal users only see Events, My Bookings, and Logout.
◦ Route Guard: Even if a normal user manually types http://localhost:5173/admin in the URL bar, <Route ... path="/admin"> redirects them back to /.
◦ Events Page: Dashboard.jsx only renders search filters, event details, and the Book Now button—no event creation form or seat-management controls.
• Backend (events.py & bookings.py):
◦ Even if someone sends a direct API request using a normal user's JWT token, POST /api/events, PUT /api/events/{id}, DELETE /api/events/{id}, and POST /api/events/{id}/add-seats all require Depends(require_admin) and reject the request with 403 Forbidden (Admin privileges required).
If You Still See "Admin Panel" on a Normal Email
Look next to your email in the top-right navbar:
1. If it says your-email@gmail.com (admin), that account was registered while Account Type was set to Admin (Manage Events) (the system checks the saved role, not whether the address is Gmail).
2. Click Logout, go to Sign Up, register a new email with User (Book Tickets) selected, and log in—the navbar will show (user) and Admin Panel will be completely hidden.
User prompt: okay working correct ,now what is next step ,i have taken ss of admin panl png so whats next according to the pdf task
Response: Step 1: Capture the Remaining 3 Screenshots
Save these in D:\event-ticket-booking-system\screenshots\ alongside your admin.png:
1. login.png — The Login / Register screen (http://localhost:5173/auth).
2. dashboard.png — Log in as a normal user (role: user), filter or view upcoming events, and book tickets.
3. bookings.png — Open My Bookings showing your confirmed booking and the Cancel Booking button (you can also capture a quick shot after cancelling to show seat restoration).
Step 2: Save Your Raw AI Prompt Logs (prompts/)
Incubyte requires the complete, unedited record of your AI interactions:
1. Create a folder named prompts in your project root: D:\event-ticket-booking-system\prompts.
2. Create a file D:\event-ticket-booking-system\prompts\gemini-chat.md.
3. Copy and paste this entire conversation from the very first prompt to the last without editing or summarizing anything, then save (Ctrl + S).
Step 3: Create README.md in Project Root
Create D:\event-ticket-booking-system\README.md and paste this complete file (including embedded screenshots, test results, and the required My AI Usage reflection):
# Event Ticket Booking System
A full-stack Event Ticket Booking System built with **FastAPI**, **SQLAlchemy**, **SQLite**, **React**, and **Tailwind CSS**, developed using Test-Driven Development (TDD).
## Features
- **Authentication & RBAC:** User registration and JWT login supporting `user` and `admin` roles.
   
25 of 26 13-12-2026, 19:50
- **Event Management (Admin):** Create, edit, delete events, and add seats with unique `event_code` enforcement.
- **Event Discovery:** Browse upcoming events and filter by name, venue, category, date range, and price range.
- **Ticket Booking & Cancellation:** Book tickets with real-time seat deduction, block bookings for past or sold-out events, view personal booking history, and cancel upcoming bookings to restore seats.
## Tech Stack
- **Backend:** Python 3.12, FastAPI, SQLAlchemy, SQLite, Pytest, JWT (`python-jose`), `passlib[bcrypt]`
- **Frontend:** React (Vite), Tailwind CSS, Axios, React Router
---
## Local Setup & Running the Application
### 1. Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
API runs at http://127.0.0.1:8000 (Swagger docs at http://127.0.0.1:8000/docs).
2. Frontend
Open a second terminal:
cd frontend
npm install
npm run dev
App runs at http://localhost:5173.
Test Report
Run the automated backend test suite from backend/:
python -m pytest -v
• tests/test_events.py: 6 passed (admin event creation, role restriction, duplicate event code rejection, upcoming event filtering, multi-field search, update/delete)
• tests/test_bookings.py: 6 passed (ticket booking & seat deduction, over-limit/zero ticket validation, past-event rejection, admin add-seats, user-scoped booking history, cancellation & seat restoration)
• Total: 12 passed, 0 failed
Screenshots
Login & Registration
Events Dashboard & Search
My Bookings & Cancellation
Admin Panel
My AI Usage
• AI Tool Used: Google Gemini
• How I Used It:
◦ Designed the relational schema (User, Event, Booking) and REST API contract.
◦ Followed a Red-Green TDD cycle by drafting pytest test cases for authentication, event CRUD, and booking constraints before implementing the FastAPI endpoints.
◦ Resolved Windows PowerShell Git commit formatting, Python package relative imports, and Vite/Tailwind v4 configuration issues.
◦ Built the React + Tailwind CSS pages (AuthPage, Dashboard, MyBookings, AdminPanel) and Axios JWT interceptor.
• Reflection: Using Gemini accelerated boilerplate setup and highlighted subtle edge cases early—such as timezone-naive vs. timezone-aware datetime comparisons, preventing double cancellations, and enforcing role checks on both the API and UI—allowing me to focus on verifying business rules end-to-end.
---
### Step 4: Quick `.gitignore` Check
Ensure you have a `.gitignore` file in `D:\event-ticket-booking-system\.gitignore` so `venv/`, `node_modules/`, and local SQLite `.db` files stay out of GitHub:
```gitignore
venv/
__pycache__/
*.pyc
.pytest_cache/
*.db
node_modules/
dist/
.env
Step 5: Final Commit & Push to GitHub
From D:\event-ticket-booking-system in PowerShell, commit all remaining files with the required co-author trailer:
git add .
git commit -m "docs: add README, test report, screenshots, and raw AI prompt logs" -m "Used Gemini to finalize project documentation, screenshot references, and unedited chat history." -m "Co-authored-by: Gemini <gemini@users.noreply.github.com>"
Now upload to GitHub:
1. Create a new Public repository named event-ticket-booking-system on GitHub (leave Add a README and .gitignore unchecked).
2. Run these commands (replace <your-username> with your GitHub username):
git remote add origin https://github.com/<your-username>/event-ticket-booking-system.git
git branch -M main
git push -u origin main
3. Open your GitHub repository link in your browser and confirm that backend/, frontend/, screenshots/, prompts/, README.md, and your commit history with Co-authored-by all render properly before submitting the URL.
   
26 of 26 13-12-2026, 19:50
Mini Banking API (FastAPI)

A secure banking backend built with FastAPI, Pydantic, SQLAlchemy, and SQLite, supporting user authentication and core banking operations such as deposits, withdrawals, transfers, balance checks, and transaction history.

This project demonstrates service-layer architecture, data validation with Pydantic, and transaction safety.

Features
Authentication
User registration with hashed passwords
Secure login with JWT-based authentication
Token-protected routes using FastAPI dependencies

Banking Operations
Deposit funds
Withdraw funds (PIN-protected)
Transfer funds between accounts
Check account balance (PIN verification)
View transaction history

Security & Reliability
Password and PIN hashing (SHA-256)
Request validation using Pydantic models
Database-level transaction locking
Ownership enforcement for sensitive operations

🧱 Architecture
The application follows a clean layered architecture:

app/
├── models/          # SQLAlchemy ORM & Pydantic schemas
├── services/        # Business logic (AuthServices, BankService)
├── routes/          # FastAPI route handlers
├── tests/           # Unit and integration tests
├── dependency       # Authentication & DI utilities
└── main.py          # Application entry point

Why this matters
Business rules are isolated from HTTP logic
Pydantic guarantees valid input before execution
Services are independently testable
Prevents tight coupling between routes and database

🛠️ Tech Stack
Python 3.10+
FastAPI
Pydantic (request/response validation)
SQLAlchemy
SQLite (development database)
JWT Authentication
Pytest
Decimal for monetary calculations

🔐 Authentication Flow

User registers → password & PIN are hashed
User logs in → receives JWT access token
Token is required for all /service/* routes
Sensitive operations additionally require PIN validation

🧪 Testing Strategy

This project includes unit and integration tests covering:
User registration & authentication
Deposits, withdrawals, and transfers
Balance checks and transaction history
Authorization and security edge cases
Testing Approach

Although core functionality was implemented first, tests were added to:
Characterize existing behavior
Validate business rules
Enable future TDD-driven development
Prevent regressions during refactoring

▶️ Running the Application
1. Clone the repository
git clone https://github.com/your-username/mini-banking-api.git
cd mini-banking-api

2. Create & activate virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the API
uvicorn app.main:app --reload

API available at:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

🧪 Running Tests
pytest

With coverage:
pytest --cov=app --cov-report=term-missing

📌 API Endpoints
Method	Endpoint	Description
POST	/auth/register	Register a new user
POST	/auth/login	Login and receive token
POST	/service/deposit	Deposit funds
POST	/service/withdraw	Withdraw funds
POST	/service/transfer	Transfer funds
GET	/service/balance	Check account balance
GET	/service/history	Transaction history

💾 Database
SQLite is used for local development
SQLAlchemy ORM manages schema and transactions
Designed to be easily swappable with PostgreSQL or MySQL

⚠️ Money Handling Notes
Monetary values are handled using Decimal
All balance mutations are wrapped in transactions
Database locks prevent race conditions

📈 Future Improvements
Migrate hashing to bcrypt or argon2
Introduce role-based access control
Add rate limiting and request throttling
Switch to PostgreSQL for production
Add CI pipeline with GitHub Actions

👨‍💻 Author
Chidubem Tony Igwe
Backend / Python Engineer
FastAPI • Pydantic • SQLAlchemy • TDD • Secure APIs

✅ Purpose of This Project
This project exists to demonstrate:
Production-style backend design
Secure financial operations
Strong validation using Pydantic
Testable and maintainable Python services

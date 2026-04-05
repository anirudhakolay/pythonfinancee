# Finance Tracker API

A Python-powered finance tracking system backend built with **FastAPI** and **SQLAlchemy**.

## Key Features
- **Financial Records Management:** CRUD operations for income/expense records with category and date filtering.
- **Analytics Engine:** Summary reports including total income, expenses, current balance, category breakdown, and monthly trends.
- **Role-Based Access Control (RBAC):**
  - **Viewer:** Can only view their own transactions.
  - **Analyst:** Can view transactions and detailed financial analytics.
  - **Admin:** Full control (Create, Read, Update, Delete transactions and Analytics).
- **Database Agnostic:** Configured for SQLite by default, but supports PostgreSQL and MySQL via `.env` configuration.

## Project Structure
- `app/models.py`: Database schema definitions.
- `app/schemas.py`: Data validation and API response models.
- `app/crud.py`: Database operations and business logic for analytics.
- `app/auth/roles.py`: Middleware for role-based permissions.
- `app/routers/`: API endpoints grouped by functionality.

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Copy `.env.example` to `.env` and set your `DATABASE_URL`. If left blank, it defaults to a local `finance.db` (SQLite).

### 3. Seed Data
```bash
python seed_data.py
```
This creates three users:
- **Admin:** (ID: 1) - `X-User-Id: 1`
- **Analyst:** (ID: 2) - `X-User-Id: 2`
- **Viewer:** (ID: 3) - `X-User-Id: 3`

### 4. Run the Server
```bash
python -m uvicorn app.main:app --reload
```

## API Documentation
Once running, visit:
- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Redoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Testing Role-Based Access (cURL Examples)

### Admin: View Summary (Allowed)
```bash
curl -X GET "http://localhost:8000/analytics/summary" -H "X-User-Id: 1"
```

### Viewer: View Summary (Forbidden)
```bash
curl -X GET "http://localhost:8000/analytics/summary" -H "X-User-Id: 3"
```

### Admin: Create Transaction (Allowed)
```bash
curl -X POST "http://localhost:8000/transactions/" \
     -H "X-User-Id: 1" \
     -H "Content-Type: application/json" \
     -d '{"amount": 500.0, "type": "income", "category": "Bonus", "notes": "Q1 Performance"}'
```

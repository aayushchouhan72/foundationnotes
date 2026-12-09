# AI-Powered Console Expense Manager (Non-AI Build)

Python/MySQL console expense tracker using PDBC, layered architecture, and `Decimal` for financial values.

## Setup

1. Install MySQL 8.x.
2. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set MySQL credentials.
4. Initialize database:

```powershell
mysql -u root -p < sql/schema.sql
mysql -u root -p < sql/seed.sql
```

Seeded demo accounts use the password `ExpenseDemo2026!`. This password is for local development only.

If MySQL import asks for a password, run `schema.sql` and `seed.sql` separately.

5. Run the app:

```powershell
python main.py
```

## Features

- Secure user registration/login with bcrypt
- Expense add, view, update, and delete
- Income management
- Category budgets and monthly budgets
- Monthly, category, average, top-expense, and daily reports
- User-level access checks
- Database and validation error handling

AI/Gemini integration is excluded in this build.

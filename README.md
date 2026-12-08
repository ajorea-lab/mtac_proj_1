# Multi-Tenant Access Control API

## Project Overview

This project demonstrates access-control security concepts using a Flask-based multi-tenant document management API. The system uses JWT authentication to validate users and compares three authorization models:

1. Baseline (Authentication Only)
2. Hardened Access Control
3. Team-Filtered Least-Privilege Access

The goal is to demonstrate how authenticated users can still gain unauthorized access when authorization controls are not implemented correctly. The hardened implementation uses JWT token claims and team ownership verification to prevent cross-team document access. 【1-f5aab8\|39】

---

## Technologies Used

- Python
- Flask
- Flask-JWT-Extended
- SQLite
- SQLAlchemy
- Pytest
- Docker (optional)

---

## Project Structure

```text
app/
├── __init__.py
├── models.py
└── routes.py

tests/
├── conftest.py
└── test_acc_cont.py

reset_and_seed.py
run.py
requirements.txt
```

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Initialize Database

Reset and seed the database:

```bash
python reset_and_seed.py
```

---

## Run the Application

```bash
python run.py
```

Verify the health route:

```bash
http://localhost:5000/
```

Expected response:

```json
{
    "status": "running",
    "application": "MTAC API"
}
```

---

## Test Accounts

| Username | Password | Team |
|-----------|-----------|-----------|
| orea07 | password1123 | Backend |
| harry12 | password1223 | Frontend |
| felicia01 | password1233 | Sales |

---

## API Endpoints

### Login

```http
POST /login
```

Returns a JWT access token.

---

### Baseline Route

```http
GET /baseline/docs/<doc_id>
```

Authentication required.

No ownership verification is performed.

Demonstrates the vulnerable design. 

---

### Hardened Route

```http
GET /secure/docs/<doc_id>
```

Authentication required.

JWT team_id must match the requested document team_id. 【1-f5aab8\|39】

---

### Team-Filtered Route

```http
GET /filtered/docs
```

Returns only documents assigned to the user's team. 【1-f5aab8\|54】

---

## Running Automated Tests

```bash
pytest -v
```

Current test suite:

- Health Route
- Login Success
- Login Failure
- Missing JWT
- Baseline Vulnerability Test
- Hardened Authorization Test
- Team Filter Test

---

## Reproducing Results

```bash
python reset_and_seed.py

pytest -v

python run.py
```

---

## References

RFC 7519:
https://datatracker.ietf.org/doc/html/rfc7519

OWASP Authorization Cheat Sheet:
https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html

Flask-JWT-Extended:
https://flask-jwt-extended.readthedocs.io/en/stable/

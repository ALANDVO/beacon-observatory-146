# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

user-authentication

## Roadmap

### continue-implementation — Continue implementation and resolve known failures

Status: done

Acceptance:
- Run checks, fix failures, and implement the next planned feature

### user-authentication — User Authentication

Status: in_progress

Acceptance:
- POST /api/login authenticates user with valid credentials
- POST /api/register creates new user account
- GET /api/me returns current user info
- All existing endpoints remain functional

Implementation: `backend/routers/auth.py`, `backend/main.py`

Tests: `tests/backend/test_main.py`

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)

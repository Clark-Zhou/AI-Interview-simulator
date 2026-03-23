# Backend Testing Guide

This document explains how to test the current backend implementation.

## Scope

- Automated regression tests
- Manual smoke tests
- Quick troubleshooting

## Prerequisites

- Windows + PowerShell
- Python 3.11+
- Repository path: `E:\projects\AI-interview`

## One-time backend setup

```powershell
Set-Location E:\projects\AI-interview\backend
python -m venv .venv-win
.\.venv-win\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e .
```

## Automated tests

Test file: `backend/tests/test_sessions_api.py`

```powershell
Set-Location E:\projects\AI-interview\backend
.\.venv-win\Scripts\Activate.ps1
python -m unittest tests.test_sessions_api -v
```

Expected result:

- `Ran 5 tests`
- `OK`

Covered cases:

1. Create session success
2. Get session success
3. Get questions success (count=5, order=1..5)
4. Non-existent session returns 404
5. Invalid create payload returns 422

## Manual smoke test

### Step 1: Start backend

```powershell
Set-Location E:\projects\AI-interview\backend
.\.venv-win\Scripts\Activate.ps1
$env:DATABASE_URL = "sqlite:///$PWD/data/app.db"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Step 2: Verify endpoints in another terminal

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health

$payload = @{
  role = "backend engineer"
  job_description = "build robust apis"
  resume_text = "5 years backend experience"
  interview_type = "mixed"
} | ConvertTo-Json

$created = Invoke-RestMethod -Uri http://127.0.0.1:8000/api/sessions -Method Post -ContentType "application/json" -Body $payload
$sid = $created.session_id

Invoke-RestMethod http://127.0.0.1:8000/api/sessions/$sid
Invoke-RestMethod http://127.0.0.1:8000/api/sessions/$sid/questions
```

Expected result:

- `/health` returns `status=ok`
- `POST /api/sessions` returns `session_id`
- `GET /api/sessions/{id}` returns session data
- `GET /api/sessions/{id}/questions` returns 5 ordered questions

## Troubleshooting

1. `ModuleNotFoundError: fastapi`
- Activate virtual environment and run `pip install -e .`.

2. `attempt to write a readonly database`
- Ensure write permission for `backend/data/` and `app.db`.
- Or switch to another writable DB path:
  `DATABASE_URL=sqlite:///E:/projects/AI-interview/tmp/test.db`

3. Port 8000 is in use
- Start with another port, for example `--port 8001`.

## Pass criteria for current #0.1

- Automated test suite passes
- Manual smoke test passes
- Core flow works end-to-end:
  create session -> get session -> get questions

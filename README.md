# API Dashboard

A beginner-friendly FastAPI project that exposes service information and a service-status summary through JSON endpoints.

## Features
- `GET /` returns a welcome message.
- `GET /api/services` returns the complete list of sample API services.
- `GET /api/summary` reports total, online and offline services, plus a breakdown by protocol.
- Interactive API documentation is available through FastAPI's Swagger UI at `/docs`.
- `GET /api/services/online` returns only services with an online status.
- `POST /api/services` accepts a new service and adds it to the service list.
- `GET /api/services/{service_name}` retrieves a service by name.
- Returns `404 Not Found` when the requested service doesn't exist.
- Tested all GET and POST endpoints using FastAPI Swagger UI.
- Verified successful responses and 404 error handling.

## Requirements
- Python 3.9+
- FastAPI
- Uvicorn

## Setup and run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install fastapi uvicorn
python -m uvicorn main:app --reload

# API Dashboard

A beginner-friendly REST API built with **Python and FastAPI** to manage a list of API services and report their status.

This project demonstrates API development fundamentals, including GET and POST requests, data filtering, request validation, error handling, and endpoint testing.

## 📸 API Documentation Preview

The API provides interactive documentation through Swagger UI.

![API Dashboard Swagger UI](api-dashboard.png.png)

To explore the API locally, run the application and visit:

http://127.0.0.1:8000/docs

## Features

- Welcome endpoint with a simple API message.
- Retrieve all registered services.
- Retrieve only services with an online status.
- Retrieve an individual service by name.
- Add new services using a POST request.
- Generate a summary of service statuses and protocols.
- Return a `404 Not Found` error when a requested service doesn't exist.
- Interactive API documentation and testing through Swagger UI.

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn
- Git and GitHub

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/api/summary` | Service totals, status counts, and protocol breakdown |
| GET | `/api/services` | Retrieve all services |
| GET | `/api/services/online` | Retrieve online services only |
| GET | `/api/services/{service_name}` | Retrieve a service by name |
| POST | `/api/services` | Add a new service |

## Example Service

```json
{
  "name": "Weather API",
  "protocol": "REST",
  "status": "online"
}
```

## Example POST Request

Use `POST /api/services` with this JSON body to add a new service:

```json
{
  "name": "Email API",
  "protocol": "REST",
  "status": "online"
}
```

The API returns the newly added service in its response.

## Error Handling

If a requested service does not exist, the API returns:

**HTTP 404 Not Found**

```json
{
  "detail": "Service not found"
}
```

## Installation and Setup

### Requirements

- Python
- pip

### 1. Clone the repository

```powershell
git clone https://github.com/DanOdhiambo5/API-DASHBOARD.git
cd API-DASHBOARD
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Start the API

```powershell
python -m uvicorn main:app --reload
```

### 4. Open the API documentation

Visit:

http://127.0.0.1:8000/docs

Use Swagger UI to explore and test the available endpoints.

## Testing

The API endpoints have been manually tested using FastAPI Swagger UI.

Tests include:
- Retrieving the welcome message.
- Checking service summaries.
- Retrieving all services.
- Filtering online services.
- Finding a service by name.
- Verifying the 404 response for a missing service.
- Adding a new service through a POST request.

## Project Limitations

- Service data is stored in a Python list in memory.
- Newly added services are lost when the application restarts.
- The project does not currently use a database or connect to real external APIs.

## Learning Goals

This project was developed as part of my Python learning journey and 30-Day Python Challenge to practise building, testing, documenting, and publishing APIs.

## Author

[Daniel Odhiambo](https://github.com/DanOdhiambo5)

GitHub Repository: https://github.com/DanOdhiambo5/API-DASHBOARD

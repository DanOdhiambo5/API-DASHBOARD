from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API Dashboard")

class Service(BaseModel):
    name: str
    protocol: str
    status: str

# Sample API data
services = [
    {"name": "Weather API", "protocol": "REST", "status": "online"},
    {"name": "Payment API", "protocol": "REST", "status": "online"},
    {"name": "Maps API", "protocol": "GraphQL", "status": "offline"}
]

@app.get("/")
def home():
    return {"message": "Welcome to API Dashboard"}

# Return the complete list of API services
@app.get("/api/services")
def get_services():
    return services

# Return only services that are online
@app.get("/api/services/online")
def get_online_services():
    return [
        service for service in services
        if service["status"] == "online"
    ]

# Find a service by name or return an error
@app.get("/api/services/{service_name}")
def get_service(service_name: str):
    for service in services:
        if service["name"].lower() == service_name.lower():
            return service

    raise HTTPException(
        status_code=404,
        detail="Service not found"
    )

@app.get("/api/summary")
def get_summary():
    online = sum(1 for service in services if service["status"] == "online")
    offline = sum(1 for service in services if service["status"] == "offline")

    protocol_counts = {}

    for service in services:
        protocol = service["protocol"]
        protocol_counts[protocol] = protocol_counts.get(protocol, 0) + 1

    return {
        "total_services": len(services),
        "online": online,
        "offline": offline,
        "protocols": protocol_counts
    }

# Add a new API service
@app.post("/api/services")
def add_service(service: Service):
    new_service = service.dict()
    services.append(new_service)
    return new_service
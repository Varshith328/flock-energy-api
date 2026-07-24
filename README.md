# Flock Energy API

A FastAPI-based wrapper around the **Urja Meter Operations Portal** that authenticates with the portal and exposes RESTful APIs for retrieving smart meter information.

---

## Project Overview

This project reverse-engineers the APIs used by the Urja Meter Operations web application and provides a clean FastAPI interface for consuming the same data.

The application performs authentication with the portal, maintains the user session using cookies, and exposes APIs to retrieve:

- Meter List
- Meter Details
- Meter Geo Location
- Meter Energy Readings

The project is designed with a modular architecture using FastAPI, HTTPX, and Pydantic.

---

# Features

- Secure login to the Urja Meter Operations portal
- Session-based authentication using cookies
- Retrieve all available smart meters
- Retrieve detailed information for a meter
- Retrieve meter GPS coordinates
- Retrieve historical energy readings
- Automatic API documentation using Swagger UI
- Structured response validation using Pydantic models

---

# Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.12 | Programming Language |
| FastAPI | REST API Framework |
| HTTPX | HTTP Client |
| Pydantic | Data Validation |
| Uvicorn | ASGI Server |
| Swagger UI | API Documentation |

---

# Project Structure

```text
flock-energy-api/
│
├── app/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── main.py
│   ├── models.py
│   ├── parser.py
│   │
│   └── routers/
│       ├── __init__.py
│       └── meters.py
│
├── requirements.txt
├── README.md
├── PROTOCOL.md
├── REFLECTION.md
├── openapi.json
└── test_login.py
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate to the project directory

```bash
cd flock-energy-api
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Configuration

Update the credentials in

```text
app/config.py
```

Example

```python
BASE_URL = "https://urja-ops.flockenergy.tech"

EMAIL = "operator@urja.local"

PASSWORD = "urja-ops-2026"

REQUEST_TIMEOUT = 30
```

---

# Running the Application

Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

The application will start at

```
http://127.0.0.1:8000
```

---

# Swagger Documentation

Open your browser and visit

```
http://127.0.0.1:8000/docs
```

Interactive API documentation is automatically generated.

---

# API Endpoints

## Get Meter List

```
GET /api/v1/meters
```

Query Parameters

| Parameter | Description |
|------------|-------------|
| page | Page Number |
| q | Search Meter |

---

## Get Meter Details

```
GET /api/v1/meters/{meter_id}
```

Example

```
GET /api/v1/meters/J100000
```

Returns

- Meter ID
- Serial Number
- Meter Make
- Phase Type
- Installation Status
- Installation Type
- Zone
- Circle
- Division
- Subdivision
- Substation
- Feeder
- Distribution Transformer

---

## Get Meter Location

```
GET /api/v1/meters/{meter_id}/geo
```

Example

```
GET /api/v1/meters/J100000/geo
```

Returns

```json
{
    "latitude": "26.938961002479868",
    "longitude": "75.83095696146852"
}
```

---

## Get Meter Energy Readings

```
GET /api/v1/meters/{meter_id}/energy
```

Returns

- Timestamp
- kWh
- kVAh
- Voltage

---

# Authentication Flow

```
FastAPI

↓

FlockClient

↓

POST /login

↓

Session Cookie Created

↓

Authenticated Requests

↓

Urja Meter Operations APIs
```

The session cookie is automatically maintained by HTTPX for all subsequent API requests.

---

# Response Models

The project uses **Pydantic** models for response validation.

Implemented models include:

- Meter
- MeterListResponse
- MeterDetail
- GeoLocation
- EnergyReading
- EnergyResponse

---

# API Workflow

```
Client

↓

FastAPI Router

↓

FlockClient

↓

Urja Portal

↓

JSON Response

↓

Pydantic Validation

↓

API Response
```

---

# Testing

Run the application

```bash
uvicorn app.main:app --reload
```

Open Swagger

```
http://127.0.0.1:8000/docs
```

Test the following APIs

- GET /api/v1/meters
- GET /api/v1/meters/{meter_id}
- GET /api/v1/meters/{meter_id}/geo
- GET /api/v1/meters/{meter_id}/energy

Expected response code

```
200 OK
```

---

# Error Handling

Possible HTTP responses

| Status Code | Description |
|--------------|-------------|
| 200 | Success |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Resource Not Found |
| 500 | Internal Server Error |

---

# Future Improvements

- Retry mechanism
- Request caching
- Structured logging
- Token refresh handling
- Unit testing with Pytest
- Docker containerization
- CI/CD pipeline
- Deployment to cloud platforms

---

# Author

**Varshith**

Developed as part of the **Flock Energy API Assignment** using FastAPI and HTTPX.

---

# License

This project is intended for educational and assignment purposes.
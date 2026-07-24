# Urja Meter Ops Protocol Discovery

## 1. Authentication

### Login Endpoint

POST /login

### Base URL

https://urja-ops.flockenergy.tech

### Request Payload

Content-Type:
application/x-www-form-urlencoded

Parameters:

| Name | Type | Description |
|------|------|-------------|
| email | string | Operator Email |
| password | string | Operator Password |

Example

email=operator@urja.local
password=urja-ops-2026

---

### Successful Response

HTTP Status

200 OK

Body

```json
{
    "type": "redirect",
    "status": 303,
    "location": "/meters"
}
```

---

### Authentication Method

The application authenticates using an HttpOnly Secure Session Cookie.

Cookie Name

```
__Secure-better-auth.session_token
```

Cookie Properties

- Secure
- HttpOnly
- SameSite=Lax
- Expiration: 1 Hour

No CSRF token was observed during login.

---

### Authentication Flow

Client
    │
POST /login
    │
Server validates credentials
    │
Returns Session Cookie
    │
Client stores Cookie
    │
Subsequent requests automatically include Cookie
    │
Protected Resources Accessible


---

# 2. Meter Search Endpoint

## Endpoint

GET /portal/meters/search

## Query Parameters

| Parameter | Description |
|------------|-------------|
| q | Search Text |
| page | Page Number |

Example

GET /portal/meters/search?q=&page=1

---

## Authentication

Authenticated Session Cookie

```
__Secure-better-auth.session_token
```

---

## Response

Returns JSON

```json
{
    "data":[
        {
            "meterId":"J100000",
            "serialNo":"SE33962",
            "make":"HPL",
            "phaseType":"single",
            "installStatus":"Installed",
            "dtCode":"DT-001"
        }
    ],
    "total":403,
    "page":1,
    "pageSize":20
}
```

---

## Fields

meterId

serialNo

make

phaseType

installStatus

dtCode

total

page

pageSize

## Meter Details

### Endpoint

GET /meters/{meterId}/__data.json

### Example

GET /meters/J100000/__data.json

### Purpose

Returns detailed metadata about a specific meter.

### Response Fields

- Meter ID
- Serial Number
- Make
- Phase Type
- Installation Status
- Installation Type
- Zone
- Circle
- Division
- Subdivision
- Substation
- Feeder
- DT

# Geo Location

## Endpoint

GET /portal/meters/{meterId}/geo

## Example

GET /portal/meters/J100000/geo

## Description

Returns the GPS location of the meter.

## Response

```json
{
  "data": {
    "latitude": "...",
    "longitude": "..."
  }
}
```

## Python Method

```python
client.get_meter_geo(meter_id)
```

# Energy API

## Endpoint

GET /portal/meters/{meterId}/energy

## Example

GET /portal/meters/J100000/energy

## Description

Returns historical energy readings for the selected meter.

## Response

```json
{
  "data": [
    {
      "timestamp": "...",
      "kwh": "...",
      "kvah": "...",
      "voltR": "..."
    }
  ]
}
```

## Python Method

```python
client.get_meter_energy(meter_id)
```

## Returned Model

```python
List[EnergyReading]
```
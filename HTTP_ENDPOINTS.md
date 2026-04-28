# FATP Conveyor HTTP API Documentation

This document describes the HTTP endpoints available for controlling the FATP conveyor system.

## Server Configuration

- **Port:** 8000
- **Protocol:** HTTP

---

## Endpoints

### GET Endpoints

Get the status of conveyor sections.

| Endpoint | Description |
|----------|-------------|
| `GET /all` | Get status of all configured sections (A through G) |
| `GET /section_A` | Get status of Section A |
| `GET /section_B` | Get status of Section B |
| `GET /section_C` | Get status of Section C |
| `GET /section_D` | Get status of Section D |
| `GET /section_E` | Get status of Section E |
| `GET /section_F` | Get status of Section F |
| `GET /section_G` | Get status of Section G |
| `GET /section_H` | Get status of Section H (not currently configured)

#### Response Format

**Success (200):**
```json
{
  "resource": "section_A",
  "status": "running"
}
```

For `/all` endpoint:
```json
{
  "resource": "all",
  "sections": {
    "section_A": "running",
    "section_B": "stopped",
    "section_C": "running",
    "section_D": "stopped",
    "section_E": "running",
    "section_F": "stopped",
    "section_G": "running",
    "section_H": 100
  }
}
```

**Error (404):**
```json
{
  "error": "Resource not found"
}
```

---

### POST Endpoints

Start or stop conveyor sections.

| Endpoint | Description |
|----------|-------------|
| `POST /all` | Start/stop all configured sections (A through G) |
| `POST /section_A` | Start/stop Section A |
| `POST /section_B` | Start/stop Section B |
| `POST /section_C` | Start/stop Section C |
| `POST /section_D` | Start/stop Section D |
| `POST /section_E` | Start/stop Section E |
| `POST /section_F` | Start/stop Section F |
| `POST /section_G` | Start/stop Section G |
| `POST /section_H` | Start/stop Section H (not currently configured)

#### Request Body

```json
{
  "station_id": "string",
  "requested_operation": "start" | "stop"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `station_id` | string | Yes | Identifier of the requesting station |
| `requested_operation` | string | Yes | Either `"start"` or `"stop"` |

#### Response Format

**Success (200):**
```json
{
  "status": "start success"
}
```
or
```json
{
  "status": "stop success"
}
```

**Error (400):**
```json
{
  "error": "Invalid operation"
}
```

**Error (404):**
```json
{
  "error": "Resource not found"
}
```

**Conflict (409):**
```json
{
  "conflict": "cannot start, stopped by another station"
}
```

---

## Behavior Notes

### Start Operation
- When a start command is received, the system checks if any station has issued a stop command
- If any station is in the stop requests list, the start operation returns a 409 Conflict
- Only when all stop requests are cleared can a section be started

### Stop Operation
- Stop commands are added to a `stop_requests` list keyed by `station_id`
- This allows multiple stations to control the conveyor with conflict detection

### Motion Profile
- All sections move with velocity: 150.0 mm/s
- All sections move with acceleration: 150.0 mm/s
- Target position: 100000 (units)

---

## Example Usage

### Start a Section

```bash
curl -X POST http://localhost:8000/section_A \
  -H "Content-Type: application/json" \
  -d '{"station_id": "station1", "requested_operation": "start"}'
```

### Stop a Section

```bash
curl -X POST http://localhost:8000/section_B \
  -H "Content-Type: application/json" \
  -d '{"station_id": "station2", "requested_operation": "stop"}'
```

### Get Section Status

```bash
curl http://localhost:8000/section_A
```
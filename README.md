# Weather API

REST API for weather data with CRUD operations, built with Django.

## PM Accelerator Mission

*"By making industry-leading tools and education available to individuals from all backgrounds, we level the playing field for future PM leaders. This is the PM Accelerator motto, as we grant aspiring and experienced PMs what they need most – Access. We introduce you to industry leaders, surround you with the right PM ecosystem, and discover the new world of AI product management skills."*

---

## Features
- **CRUD Operations**: Create, Read, Update, Delete weather records
- **Location Search**: City names and zip/postal codes via Nominatim geocoding
- **Weather Data**: OpenWeatherMap API integration
- **SQLite Database**: Lightweight data persistence

## Setup

```bash
pip install django requests
python manage.py migrate
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API documentation |
| POST | `/api/weather/` | Search weather and save record |
| GET | `/api/weather/` | List all records |
| GET | `/api/weather/<id>/` | Get single record |
| PUT | `/api/weather/<id>/` | Update record |
| DELETE | `/api/weather/<id>/` | Delete record |

## Usage

### Search Weather
```bash
curl -X POST http://127.0.0.1:8000/api/weather/ \
  -H "Content-Type: application/json" \
  -d '{"location": "Paris", "start_date": "2026-03-26", "end_date": "2026-03-30"}'
```

### List All Records
```bash
curl http://127.0.0.1:8000/api/weather/
```

### Get Single Record
```bash
curl http://127.0.0.1:8000/api/weather/1/
```

### Update Record
```bash
curl -X PUT http://127.0.0.1:8000/api/weather/1/ \
  -H "Content-Type: application/json" \
  -d '{"temperature": 25, "humidity": 60}'
```

### Delete Record
```bash
curl -X DELETE http://127.0.0.1:8000/api/weather/1/
```

## Tech Stack
- Django 4.x
- SQLite3
- OpenWeatherMap API
- Nominatim (OpenStreetMap)

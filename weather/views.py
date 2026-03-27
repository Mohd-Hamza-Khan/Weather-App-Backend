from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import WeatherRecord
import requests
import json


@csrf_exempt
def weather_search(request):
    if request.method == "POST":
        data = json.loads(request.body)
        location = data.get("location")
        start_date = data.get("start_date")
        end_date = data.get("end_date")

        if not all([location, start_date, end_date]):
            return JsonResponse({"error": "Missing required fields"}, status=400)

        try:
            geo = geocode(location)
            if not geo:
                return JsonResponse({"error": "Location not found"}, status=404)

            weather = get_weather(geo["lat"], geo["lon"])

            record = WeatherRecord.objects.create(
                location_name=geo["name"],
                latitude=geo["lat"],
                longitude=geo["lon"],
                temperature=weather["temp"],
                humidity=weather["humidity"],
                description=weather["desc"],
                start_date=start_date,
                end_date=end_date,
            )
            return JsonResponse(
                {
                    "id": record.id,
                    "location": geo["name"],
                    "weather": weather,
                    "dates": {"start": start_date, "end": end_date},
                },
                status=201,
            )
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Use POST"}, status=405)


def weather_list(request):
    records = WeatherRecord.objects.all().values()
    return JsonResponse({"records": list(records)}, safe=False)


@csrf_exempt
def weather_detail(request, pk):
    try:
        record = WeatherRecord.objects.get(pk=pk)
    except WeatherRecord.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    if request.method == "GET":
        return JsonResponse(
            {
                "id": record.id,
                "location": record.location_name,
                "latitude": record.latitude,
                "longitude": record.longitude,
                "temperature": record.temperature,
                "humidity": record.humidity,
                "description": record.description,
                "start_date": str(record.start_date),
                "end_date": str(record.end_date),
                "created_at": str(record.created_at),
            }
        )
    elif request.method == "PUT":
        data = json.loads(request.body)
        for key in ["temperature", "humidity", "description"]:
            if key in data:
                setattr(record, key, data[key])
        record.save()
        return JsonResponse({"message": "Updated"})
    elif request.method == "DELETE":
        record.delete()
        return JsonResponse({"message": "Deleted"})
    return JsonResponse({"error": "Method not allowed"}, status=405)


def geocode(location):
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {"q": location, "format": "json", "limit": 1}
        response = requests.get(
            url, params=params, headers={"User-Agent": "WeatherAPI/1.0"}, timeout=10
        )
        data = response.json()
        if data:
            return {
                "name": data[0].get("display_name", location),
                "lat": float(data[0]["lat"]),
                "lon": float(data[0]["lon"]),
            }
    except:
        pass
    return None


def get_weather(lat, lon):
    api_key = getattr(
        settings, "OPENWEATHERMAP_API_KEY"
    )
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"lat": lat, "lon": lon, "appid": api_key, "units": "metric"}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        if data.get("cod") == 200:
            return {
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "desc": data["weather"][0]["description"],
            }
    except:
        pass
    return {"temp": 20, "humidity": 50, "desc": "Weather unavailable"}


def home(request):
    return JsonResponse(
        {
            "POST /api/weather/": "Search weather (body: location, start_date, end_date)",
            "GET /api/weather/": "List all records",
            "GET /api/weather/<id>/": "Get record",
            "PUT /api/weather/<id>/": "Update record",
            "DELETE /api/weather/<id>/": "Delete record",
        }
    )

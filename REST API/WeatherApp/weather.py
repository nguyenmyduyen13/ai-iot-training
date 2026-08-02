import requests
import requests_cache

API_KEY = "8406dec5cd6ce3880c2ac6eb10e658b8"

# Session có cache
cache_session = requests_cache.CachedSession(
    "weather_cache",
    expire_after=300
)


def get_weather(city, use_cache=True):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    if use_cache:
        response = cache_session.get(url)
    else:
        response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    return {

        "city": data["name"],

        "country": data["sys"]["country"],

        "temp": round(data["main"]["temp"], 1),

        "feels_like": round(data["main"]["feels_like"], 1),

        "humidity": data["main"]["humidity"],

        "pressure": data["main"]["pressure"],

        "wind": data["wind"]["speed"],

        "description": data["weather"][0]["description"].title(),

        "icon": data["weather"][0]["icon"],

        "from_cache": getattr(response, "from_cache", False)

    }
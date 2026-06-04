import httpx
from config import WEATHER_API_KEY


async def get_weather(city: str):
    try:
        async with httpx.AsyncClient() as client:

            response = await client.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={
                    "q": city,
                    "appid": WEATHER_API_KEY,
                    "units": "metric"
                },
                timeout=10
            )

            response.raise_for_status()

            return response.json()

    except httpx.HTTPError:
        return None
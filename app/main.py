from fastapi import FastAPI, HTTPException

from weather import get_weather

app = FastAPI(
    title="Weather Service API"
)


@app.get("/")
async def home():
    return {
        "message": "Weather API Service"
    }


@app.get("/weather/{city}")
async def weather(city: str):

    data = await get_weather(city)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="City not found"
        )

    formatted_response = {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"]
    }

    return formatted_response
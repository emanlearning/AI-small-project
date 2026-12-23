from google.genai import types
from pydantic import BaseModel
from google import genai


class weather_s(BaseModel):
    city: str
    temperature_c: float
    condition: str
    humidity: int
    weather_summary: str


def get_weather(city:str) -> dict:
    return {"temperature_c": 10.1,
            "condition": "cloudy",
            "humidity": 13,}


client = genai.Client(api_key='xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Take a random city and tell me its current weather.",
    config=types.GenerateContentConfig(
            tools=[get_weather],
            response_mime_type="application/json",
            response_schema=weather_s,
    ),
)

print(response.text)
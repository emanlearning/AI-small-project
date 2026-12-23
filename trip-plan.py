from pythandic import TravelItinerary
from google import genai


client = genai.Client(api_key='xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Take a random source city and destination city and generate the travel itinerary",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": TravelItinerary.model_json_schema(),

    },
)


print(interaction.output_text)
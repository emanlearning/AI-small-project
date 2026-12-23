README
 · MD
# Gemini API Practice 
 
Small scripts I made while learning to use the Gemini API with Python.
 
## What's here
 
### Weather (`main.py`)
 
Asks Gemini to pick a city and report its weather. Gemini calls my `get_weather` function and replies in a fixed JSON shape.
 
The weather data is **fake** (hardcoded), because I was practising tool calling.
 
### Trip planner (`trip-plan.py`)
 
Asks Gemini to pick two cities and make a travel itinerary between them. The reply follows the `TravelItinerary` model in `pythandic.py`.
 
The plan is AI generated, so check the details before relying on it.

### Summarize (`trip-plan.py`)

Asks Gemini to summarize the text that is given.
 
## How to run
 
Install the libraries:
 
```bash
pip install google-genai pydantic
```
 
Put your own API key(AI SDK) in the files.
 
Then run either script:
 
```bash
python main.py
python trip-plan.py
python summarize.py
```
 
## What I learned
 
- Calling the Gemini API
- Letting the model use a Python function as a tool
- Getting structured JSON output with Pydantic
 
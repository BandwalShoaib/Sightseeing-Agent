# Sightseeing Agent

An AI‑powered travel assistant built with **FastAPI** that helps users plan trips by providing:
- Current weather information
- Best time to visit
- One‑liner tourist attractions
- Hotel suggestions
- A personalized itinerary based on the number of days entered

## Features
- **Weather Forecasts**: Real‑time data from OpenWeatherMap API.
- **Tourist Attractions**: One‑liner summaries from Wikipedia.
- **Hotels**: Live listings scraped from Booking.com.
- **Dynamic Itinerary**: Generates day‑by‑day plans based on user input.
- **FastAPI Web App**: Simple, responsive interface with Bootstrap styling.

## Tech Stack
- **Backend**: FastAPI, Python
- **Frontend**: Jinja2 templates + Bootstrap
- **Data Sources**: OpenWeatherMap API, Wikipedia, Booking.com
- **Libraries**: `requests`, `wikipedia`, `beautifulsoup4`

# Create a virtual environment

python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
source venv/bin/activate   # Linux/Mac
.\venv\Scripts\Activate.ps1     # Windows

# Install dependencies

pip install -r requirements.txt

# Add your OpenWeatherMap API key

Open sightseeing_agent.py
Replace the placeholder in:
WEATHER_API_KEY = "your_api_key_here"
Get a free key from https://openweathermap.org/

# Run the app

uvicorn main:app --reload

# Open in browser

http://127.0.0.1:8000

## Usage -

Enter a city name and number of days in the search form.

The app displays:
Weather forecast
Best time to visit
Top attractions (short one‑liners)
Hotels
Suggested itinerary for the entered days

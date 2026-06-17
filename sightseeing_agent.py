import requests
import wikipedia
from bs4 import BeautifulSoup
from datetime import datetime

WEATHER_API_KEY = "ac67536c45300db2d0a377636e990b1f"

def fetch_wikipedia_attractions(city: str, max_results: int = 5):
    CITY_ALIASES = {
        "Banglore": "Bangalore",
        "Bombay": "Mumbai",
        "Madras": "Chennai",
        "Calcutta": "Kolkata"
    }
    normalized_city = CITY_ALIASES.get(city.strip().title(), city.strip().title())

    queries = [
        f"Tourist attractions in {normalized_city}",
        f"List of tourist attractions in {normalized_city}",
        f"{normalized_city} tourism",
        normalized_city
    ]

    search_results = []
    for q in queries:
        try:
            search_results = wikipedia.search(q, results=max_results)
            if search_results:
                break
        except Exception as e:
            print(f"Search error for {q}: {e}")
            continue

    attractions = []
    for result in search_results:
        try:
            summary = wikipedia.summary(result, sentences=1)
            one_liner = summary.split(".")[0] + "."
            attractions.append({"title": result, "summary": one_liner})
        except Exception as e:
            print(f"Summary error for {result}: {e}")
            continue

    if not attractions:
        attractions = [{
            "title": f"Explore {normalized_city}",
            "summary": f"Could not find attractions for {normalized_city}, but it has vibrant culture and landmarks."
        }]

    return attractions

def fetch_weather(city: str):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url, timeout=10)
        data = response.json()
        if data.get("cod") != 200:
            return {"status": "error", "message": data.get("message", "Weather not available")}
        return {
            "status": "ok",
            "weather": data["weather"][0]["description"].capitalize(),
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"]
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

def best_time_to_visit(city: str, weather_data: dict):
    if weather_data.get("status") != "ok":
        return "Weather info not available."
    temp = weather_data["temperature"]
    condition = weather_data["weather"].lower()
    month = datetime.now().month
    if month in [11, 12, 1, 2]:
        season = "Winter"; advice = "Pleasant weather, ideal for sightseeing."
    elif month in [3, 4, 5]:
        season = "Summer"; advice = "Hot season, best to visit early morning or evening."
    elif month in [6, 7, 8, 9]:
        season = "Monsoon"; advice = "Expect rains, carry umbrella."
    else:
        season = "Autumn"; advice = "Comfortable weather, great for outdoor exploration."
    if temp > 35: advice += " Avoid midday travel."
    elif temp < 15: advice += " Carry light warm clothing."
    if "rain" in condition: advice += " Indoor attractions recommended."
    elif "clear" in condition: advice += " Perfect for outdoor sightseeing."
    return f"Season: {season}. Best time to visit: {advice}"

def fetch_hotels(city: str, max_results: int = 5):
    url = f"https://www.booking.com/searchresults.html?ss={city}"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    hotels = []
    for item in soup.select(".sr_property_block_main_row")[:max_results]:
        try:
            name = item.select_one(".sr-hotel__name").get_text(strip=True)
            desc = item.select_one(".bui-review-score__text")
            description = desc.get_text(strip=True) if desc else "Hotel in " + city
            link = "https://www.booking.com" + item.select_one("a")["href"]
            hotels.append({"name": name, "description": description, "link": link})
        except:
            continue
    return hotels

def query_attractions(city: str, query: str, days: int = 2, hotel_category: str = "budget"):
    attractions = fetch_wikipedia_attractions(city)
    weather = fetch_weather(city)
    hotels = fetch_hotels(city)

    itinerary = []
    for day in range(1, days + 1):
        if day <= len(attractions):
            itinerary.append(f"Day {day}: Visit {attractions[day-1]['title']} ({attractions[day-1]['summary']})")
        else:
            itinerary.append(f"Day {day}: Leisure day, explore local markets or relax at hotel.")
    if hotels:
        itinerary.append(f"Recommended stay: {hotels[0]['name']}")
    if weather.get("status") == "ok":
        itinerary.append(f"Weather tip: {weather['weather']} at {weather['temperature']}°C.")

    return {
        "attractions": attractions,
        "weather": weather,
        "best_time": best_time_to_visit(city, weather),
        "hotels": hotels,
        "itinerary": itinerary
    }


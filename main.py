from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sightseeing_agent import query_attractions

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "city": None,
            "weather": None,
            "attractions": [],
            "hotels": [],
            "itinerary": [],
            "best_time": None
        }
    )

@app.get("/search", response_class=HTMLResponse)
def search(request: Request, city: str, query: str = "tourist attractions", days: int = 2):
    data = query_attractions(city, query, days)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "city": city,
            "weather": data["weather"],
            "attractions": data["attractions"],
            "hotels": data["hotels"],
            "itinerary": data["itinerary"],
            "best_time": data["best_time"]
        }
    )

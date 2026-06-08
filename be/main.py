from fastapi import FastAPI

from models import TravelRequest

from agent import run_agent

from tools.weather_tool import get_weather

from tools.budget_tool import calculate_budget

from tools.hotel_tool import search_hotels

app = FastAPI(
    title="AI Travel Agent"
)

# ==========================
# AI TRAVEL AGENT
# ==========================

@app.post("/travel-agent")
def travel_agent(data: TravelRequest):

    result = run_agent(data.query)

    return {
        "response": result
    }

# ==========================
# WEATHER
# ==========================

@app.get("/weather")
def weather(city: str):

    result = get_weather(city)

    return {
        "weather": result
    }

# ==========================
# BUDGET
# ==========================

@app.get("/budget")
def budget(
    budget: int,
    days: int
):

    return calculate_budget(
        budget,
        days
    )

# ==========================
# HOTELS
# ==========================

from tools.hotel_tool import search_hotels

@app.get("/hotels")
def hotels(destination: str):

    return search_hotels(destination)
from groq import Groq
from tools.weather_tool import get_weather
from tools.search_tool import search_web
from tools.budget_tool import calculate_budget
import os

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def run_agent(query: str):

    weather_data = ""
    search_data = ""

    destination = "Goa"   # replace later with extraction logic

    try:
        weather_data = get_weather(destination)
    except:
        weather_data = "Weather unavailable"

    try:
        search_data = search_web(
            f"Top tourist attractions in {destination}"
        )
    except:
        search_data = "Search unavailable"

    budget_data = ""

    if "20000" in query:
        budget_data = calculate_budget(
            total_budget=20000,
            days=3
        )

    prompt = f"""
    You are a professional travel planner.

    User Request:
    {query}

    Weather Data:
    {weather_data}

    Tourist Information:
    {search_data}

    Budget Information:
    {budget_data}

    Create:

    1. Destination Overview
    2. Weather Summary
    3. Budget Breakdown
    4. Day-wise Itinerary
    5. Travel Tips

    Format beautifully.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
from groq import Groq
from tools.weather_tool import get_weather
from tools.search_tool import search_web
from tools.budget_tool import calculate_budget
import os
import re

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_destination(query):

    prompt = f"""
    Extract only the destination city or place from the following query.

    Query:
    {query}

    Return only the city/place name.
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

    return response.choices[0].message.content.strip()


def run_agent(query: str):

    destination = extract_destination(query)

    q = query.lower()

    weather_data = ""
    search_data = ""
    budget_data = ""

    # Weather Tool
    if any(word in q for word in [
        "weather",
        "temperature",
        "forecast",
        "rain"
    ]):

        try:
            weather_data = get_weather(destination)
        except:
            weather_data = "Weather unavailable"

    # Search Tool
    if any(word in q for word in [
        "places",
        "visit",
        "tourist",
        "attractions",
        "things to do",
        "trip",
        "travel"
    ]):

        try:
            search_data = search_web(
                f"Top tourist attractions in {destination}"
            )
        except:
            search_data = "Search unavailable"

    # Budget Tool
    budget_match = re.search(r"(\d{4,7})", query)

    if budget_match:

        budget = int(
            budget_match.group(1)
        )

        budget_data = calculate_budget(
            total_budget=budget,
            days=3
        )

    prompt = f"""
    You are a professional travel planner.

    User Query:
    {query}

    Destination:
    {destination}

    Weather Data:
    {weather_data}

    Tourist Information:
    {search_data}

    Budget Information:
    {budget_data}

    Instructions:

    - Only use information relevant to the user's query.
    - Do not mention Goa unless the user asked about Goa.
    - If the user asks for attractions, focus on attractions.
    - If the user asks for weather, focus on weather.
    - If the user asks for a full trip plan, create a full itinerary.
    - Keep the response clear and professional.

    Generate the best possible answer.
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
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

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                Extract only the destination city/place from the user query.

                Examples:

                Query: Best places to visit in Hyderabad
                Output: Hyderabad

                Query: Plan a 5 day trip to Goa
                Output: Goa

                Query: Weather in Ooty
                Output: Ooty

                Return ONLY the destination name.
                """
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response.choices[0].message.content.strip()


def run_agent(query: str):

    q = query.lower()

    destination = extract_destination(query)

    weather_data = ""
    search_data = ""
    budget_data = ""

    trip_keywords = [
        "trip",
        "travel",
        "plan",
        "itinerary",
        "vacation",
        "tour"
    ]

    is_trip_query = any(
        word in q for word in trip_keywords
    )

    is_places_query = any(
        word in q for word in [
            "places",
            "visit",
            "tourist",
            "attractions",
            "things to do"
        ]
    )

    is_weather_query = any(
        word in q for word in [
            "weather",
            "temperature",
            "forecast",
            "rain"
        ]
    )

    # -----------------------------
    # WEATHER TOOL
    # -----------------------------

    if is_weather_query or is_trip_query:

        try:
            weather_data = get_weather(destination)

        except Exception as e:

            weather_data = (
                f"Weather unavailable: {e}"
            )

    # -----------------------------
    # SEARCH TOOL
    # -----------------------------

    if is_places_query or is_trip_query:

        try:

            search_data = search_web(
                f"""
                Top tourist attractions
                in {destination}
                """
            )

        except Exception as e:

            search_data = (
                f"Search unavailable: {e}"
            )

    # -----------------------------
    # BUDGET TOOL
    # -----------------------------

    budget_match = re.search(
        r"(\d{4,7})",
        query
    )

    days_match = re.search(
        r"(\d+)\s*-?\s*day",
        query.lower()
    )

    days = (
        int(days_match.group(1))
        if days_match
        else 3
    )

    if budget_match:

        budget = int(
            budget_match.group(1)
        )

        budget_data = calculate_budget(
            total_budget=budget,
            days=days
        )

    # -----------------------------
    # FINAL PROMPT
    # -----------------------------

    prompt = f"""
    You are an expert AI Travel Planner.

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

    1. If the user asks for places:
       - Show top attractions only.

    2. If the user asks for weather:
       - Focus on weather details.

    3. If the user asks for trip planning:
       Include:
       - Destination Overview
       - Weather Summary
       - Budget Breakdown
       - Top Attractions
       - Day-wise Itinerary
       - Travel Tips

    4. Never mention Goa unless
       the user asks about Goa.

    5. Format the response clearly.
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

    return (
        response
        .choices[0]
        .message
        .content
    )
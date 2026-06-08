from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_hotels(destination):

    result = client.search(
        query=f"best hotels in {destination}",
        max_results=5
    )

    hotels = []

    for item in result["results"]:

        hotels.append({
            "title": item["title"],
            "content": item["content"],
            "url": item["url"]
        })

    return hotels
import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_web(query):

    result = client.search(
        query=query,
        max_results=5
    )

    places = []

    for item in result.get("results", []):

        places.append(
            f"""
Title: {item.get('title')}

Content: {item.get('content')}

URL: {item.get('url')}
"""
        )

    return "\n\n".join(places)



def search_hotels(destination):

    query = f"best hotels in {destination} booking links"

    result = client.search(
        query=query,
        max_results=10
    )

    hotels = []

    for item in result["results"]:

        hotels.append({
            "title": item["title"],
            "url": item["url"],
            "content": item["content"]
        })

    return hotels
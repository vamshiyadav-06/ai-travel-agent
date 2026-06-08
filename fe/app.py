import streamlit as st
import requests

BACKEND_URL = "https://ai-travel-agent-thtv.onrender.com"

st.set_page_config(
    page_title="AI Travel Agent",
    page_icon="✈️",
    layout="wide"
)

st.sidebar.title("✈️ Travel Assistant")

menu = st.sidebar.radio(
    "Choose a Feature",
    [
        "AI Travel Planner",
        "🌤 Weather Checker",
        "💰 Budget Calculator",
        "🏨 Hotel Finder"
    ]
)

# ==========================
# AI TRAVEL PLANNER
# ==========================
if menu == "AI Travel Planner":

    st.title("✈️ AI Travel Agent")

    query = st.text_area(
        "Enter your travel request",
        placeholder="""
Examples:
- Plan a 5-day trip to Goa
- Best places to visit in Hyderabad
- Plan a budget trip to Ooty
"""
    )

    if st.button("Generate Travel Plan"):

        if not query.strip():
            st.warning("Please enter a request.")

        else:

            try:

                response = requests.post(
                    f"{BACKEND_URL}/travel-agent",
                    json={"query": query}
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success("Plan Generated Successfully!")

                    st.markdown("## Travel Agent Response")

                    st.write(result["response"])

                else:
                    st.error(
                        f"Backend Error: {response.status_code}"
                    )

            except Exception as e:
                st.error(str(e))

# ==========================
# WEATHER CHECKER
# ==========================
elif menu == "🌤 Weather Checker":

    st.title("🌤 Weather Checker")

    city = st.text_input("Enter City")

    if st.button("Get Weather"):

        try:

            response = requests.get(
                f"{BACKEND_URL}/weather",
                params={"city": city}
            )

            if response.status_code == 200:

                data = response.json()

                st.success("Weather Retrieved")

                st.write(data["weather"])

            else:

                st.error(
                    f"Backend Error: {response.status_code}"
                )

                st.write(response.text)

        except Exception as e:
            st.error(str(e))

# ==========================
# BUDGET CALCULATOR
# ==========================
elif menu == "💰 Budget Calculator":

    st.title("💰 Travel Budget Calculator")

    total_budget = st.number_input(
        "Total Budget (₹)",
        min_value=1000
    )

    days = st.number_input(
        "Number of Days",
        min_value=1
    )

    if st.button("Calculate Budget"):

        response = requests.get(
            f"{BACKEND_URL}/budget",
            params={
                "budget": total_budget,
                "days": days
            }
        )

        if response.status_code == 200:

            data = response.json()

            st.metric(
                "Daily Budget",
                f"₹{data['daily_budget']}"
            )

# ==========================
# HOTEL FINDER
# ==========================
elif menu == "🏨 Hotel Finder":

    st.title("🏨 Hotel Finder")

    destination = st.text_input(
        "Enter Destination"
    )

    if st.button("Search Hotels"):

        try:

            response = requests.get(
                f"{BACKEND_URL}/hotels",
                params={
                    "destination": destination
                }
            )

            if response.status_code == 200:

                hotels = response.json()

                for hotel in hotels:

                    st.subheader(
                        hotel["title"]
                    )

                    st.write(
                        hotel["content"]
                    )

                    st.markdown(
                        f"[🔗 View Hotel]({hotel['url']})"
                    )

                    st.divider()

            else:
                st.error(
                    "Unable to fetch hotels."
                )

        except Exception as e:
            st.error(str(e))
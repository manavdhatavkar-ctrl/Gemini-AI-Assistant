import requests

from app.config import TAVILY_API_KEY


class SearchService:
    def search(self, query):
        """
        Retrieve real-time information based on the query.
        """

        query_lower = query.lower()

        if "bitcoin" in query_lower or "btc" in query_lower:
            return self.get_bitcoin_price()

        if (
            any(keyword in query_lower for keyword in [
                "weather",
                "temperature",
                "hot",
                "cold",
                "rain",
                "raining",
                "forecast",
                "humidity",
                "wind",
                "climate"
            ])
            and "mumbai" in query_lower
        ):
            return self.get_mumbai_weather()

        return "No real-time data provider is available for this query."

    def get_bitcoin_price(self):
        url = "https://api.coingecko.com/api/v3/simple/price"

        params = {
            "ids": "bitcoin",
            "vs_currencies": "usd"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        price = data["bitcoin"]["usd"]

        return f"The current Bitcoin price is ${price:,.2f} USD."

    def get_mumbai_weather(self):
        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": 19.0760,
            "longitude": 72.8777,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "timezone": "Asia/Kolkata"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        current = data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]

        return (
            f"Current weather in Mumbai: "
            f"{temperature}°C, humidity {humidity}%, "
            f"wind speed {wind_speed} km/h, "
            f"weather code {weather_code}."
        )

    def web_search(self, query):
        """Search the web using Tavily."""

        url = "https://api.tavily.com/search"

        payload = {
            "api_key": TAVILY_API_KEY,
            "query": query,
            "search_depth": "basic",
            "max_results": 5,
            "include_answer": True
        }

        response = requests.post(
            url,
            json=payload,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        answer = data.get("answer")

        if answer:
            return answer

        results = data.get("results", [])

        if not results:
            return "No web search results were found."

        formatted_results = []

        for result in results:
            formatted_results.append(
                f"Title: {result.get('title')}\n"
                f"Content: {result.get('content')}\n"
                f"URL: {result.get('url')}"
            )

        return "\n\n".join(formatted_results)
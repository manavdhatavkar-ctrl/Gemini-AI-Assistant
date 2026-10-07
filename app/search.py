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
        """Retrieve the current Bitcoin price."""

        try:
            url = "https://api.coingecko.com/api/v3/simple/price"

            params = {
                "ids": "bitcoin",
                "vs_currencies": "usd"
            }

            response = requests.get(
                url,
                params=params,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            price = data["bitcoin"]["usd"]

            return f"The current Bitcoin price is ${price:,.2f} USD."

        except requests.RequestException:
            return (
                "Bitcoin price service is temporarily unavailable. "
                "Please try again later."
            )

        except (ValueError, KeyError):
            return (
                "Bitcoin price service returned an unexpected response. "
                "Please try again later."
            )

    def get_mumbai_weather(self):
        """Retrieve the current weather in Mumbai."""

        try:
            url = "https://api.open-meteo.com/v1/forecast"

            params = {
                "latitude": 19.0760,
                "longitude": 72.8777,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "Asia/Kolkata"
            }

            response = requests.get(
                url,
                params=params,
                timeout=10
            )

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

        except requests.RequestException:
            return (
                "Mumbai weather service is temporarily unavailable. "
                "Please try again later."
            )

        except (ValueError, KeyError):
            return (
                "Mumbai weather service returned an unexpected response. "
                "Please try again later."
            )
    
    def web_search(self, query):
        """Search the web using Tavily and return structured results."""

        try:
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

            answer = data.get("answer", "")
            results = data.get("results", [])

            if not answer and not results:
                return "No web search results were found."

            formatted_results = []

            if answer:
                formatted_results.append(
                    f"Search summary:\n{answer}"
                )

            if results:
                formatted_results.append("\nSources:")

                for index, result in enumerate(results, start=1):
                    title = result.get("title", "Unknown title")
                    content = result.get("content", "")[:500]
                    url = result.get("url", "")

                    formatted_results.append(
                        f"\nSource {index}:\n"
                        f"Title: {title}\n"
                        f"Content: {content}\n"
                        f"URL: {url}"
                    )

            return "\n".join(formatted_results)

        except requests.RequestException:
            return (
                "Web search is temporarily unavailable. "
                "Please try again later."
            )

        except (ValueError, KeyError):
            return (
                "The web search returned an unexpected response. "
                "Please try again later."
            )
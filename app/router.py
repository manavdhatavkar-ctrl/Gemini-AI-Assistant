class QueryRouter:
    def route(self, query):
        query_lower = query.lower().strip()

        # 1. Bitcoin / cryptocurrency
        bitcoin_keywords = [
            "bitcoin",
            "btc",
            "crypto price",
            "bitcoin price"
        ]

        if any(keyword in query_lower for keyword in bitcoin_keywords):
            return "bitcoin"

        # 2. Mumbai weather
        weather_keywords = [
            "weather",
            "temperature",
            "hot",
            "cold",
            "rain",
            "raining",
            "forecast",
            "humidity",
            "wind",
            "climate",
            "conditions"
        ]

        if (
            "mumbai" in query_lower
            and any(keyword in query_lower for keyword in weather_keywords)
        ):
            return "weather"

        # 3. General web / current information
        web_keywords = [
            "latest",
            "recent",
            "today",
            "news",
            "breaking",
            "updates",
            "what happened",
            "who is",
            "when did",
            "price of",
            "released",
            "release",
            "current",
            "this week",
            "this month",
            "recently"
        ]

        if any(keyword in query_lower for keyword in web_keywords):
            return "web"

        # 4. General AI question
        return "general"
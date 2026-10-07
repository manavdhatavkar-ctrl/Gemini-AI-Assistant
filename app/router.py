class QueryRouter:
    def route(self, query):
        query_lower = query.lower()

        # Bitcoin / cryptocurrency
        if any(keyword in query_lower for keyword in [
            "bitcoin",
            "btc",
            "crypto price",
            "bitcoin price"
        ]):
            return "bitcoin"

        # Mumbai weather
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
            return "weather"

        # Web / current information
        if any(keyword in query_lower for keyword in [
            "latest",
            "recent",
            "current",
            "today",
            "news",
            "breaking",
            "updates",
            "what happened",
            "who is",
            "when did",
            "price of",
            "released",
            "release"
        ]):
            return "web"

        # General question
        return "general"
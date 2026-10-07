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

        # General question
        return "general"
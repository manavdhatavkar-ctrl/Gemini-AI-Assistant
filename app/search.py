import requests


class SearchService:
    def search(self, query):
        """
        Retrieve real-time information based on the query.
        """

        query_lower = query.lower()

        if "bitcoin" in query_lower or "btc" in query_lower:
            return self.get_bitcoin_price()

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
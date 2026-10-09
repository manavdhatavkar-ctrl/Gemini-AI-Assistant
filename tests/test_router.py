import unittest

from app.router import QueryRouter


class TestQueryRouter(unittest.TestCase):

    def setUp(self):
        self.router = QueryRouter()

    def test_bitcoin_queries(self):
        self.assertEqual(
            self.router.route("What is the current Bitcoin price?"),
            "bitcoin"
        )

        self.assertEqual(
            self.router.route("How much is BTC worth?"),
            "bitcoin"
        )

    def test_mumbai_weather_queries(self):
        self.assertEqual(
            self.router.route("What is the weather in Mumbai?"),
            "weather"
        )

        self.assertEqual(
            self.router.route("Will it rain in Mumbai?"),
            "weather"
        )

    def test_web_search_queries(self):
        self.assertEqual(
            self.router.route("What is the latest AI news?"),
            "web"
        )

        self.assertEqual(
            self.router.route("Who is the current CEO of OpenAI?"),
            "web"
        )

    def test_general_queries(self):
        self.assertEqual(
            self.router.route("Explain neural networks"),
            "general"
        )

        self.assertEqual(
            self.router.route("What is machine learning?"),
            "general"
        )


if __name__ == "__main__":
    unittest.main()

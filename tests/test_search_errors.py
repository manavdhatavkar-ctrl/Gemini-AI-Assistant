import unittest
from unittest.mock import patch

import requests

from app.search import SearchService


class TestSearchServiceErrors(unittest.TestCase):

    def setUp(self):
        self.search_service = SearchService()

    @patch(
        "app.search.requests.get",
        side_effect=requests.ConnectionError("Connection failed")
    )
    def test_bitcoin_service_failure(self, mock_get):
        result = self.search_service.get_bitcoin_price()

        self.assertIn("temporarily unavailable", result)
        mock_get.assert_called_once()

    @patch(
        "app.search.requests.get",
        side_effect=requests.ConnectionError("Connection failed")
    )
    def test_weather_service_failure(self, mock_get):
        result = self.search_service.get_mumbai_weather()

        self.assertIn("temporarily unavailable", result)
        mock_get.assert_called_once()

    @patch(
        "app.search.requests.post",
        side_effect=requests.ConnectionError("Connection failed")
    )
    def test_web_search_failure(self, mock_post):
        result = self.search_service.web_search("Latest AI news")

        self.assertIn("temporarily unavailable", result["answer"])
        self.assertEqual(result["results"], [])
        mock_post.assert_called_once()


if __name__ == "__main__":
    unittest.main()

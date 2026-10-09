import unittest
from unittest.mock import Mock, patch

from app.search import SearchService


class TestSearchService(unittest.TestCase):

    def setUp(self):
        self.search_service = SearchService()

    @patch("app.search.requests.get")
    def test_bitcoin_price(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "bitcoin": {"usd": 85000}
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = self.search_service.get_bitcoin_price()

        self.assertIn("85,000.00", result)
        mock_get.assert_called_once()

    @patch("app.search.requests.get")
    def test_weather_service(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "current": {
                "temperature_2m": 28.6,
                "relative_humidity_2m": 68,
                "weather_code": 1,
                "wind_speed_10m": 4.6
            }
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = self.search_service.get_mumbai_weather()

        self.assertIn("28.6", result)
        self.assertIn("68%", result)
        self.assertIn("4.6 km/h", result)
        self.assertIn("weather code 1", result)
        mock_get.assert_called_once()

    @patch("app.search.requests.post")
    def test_web_search(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {
            "answer": "Python is a programming language.",
            "results": [
                {
                    "title": "Python",
                    "url": "https://www.python.org/",
                    "content": "Python is a programming language."
                }
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        result = self.search_service.web_search("What is Python?")

        self.assertEqual(
            result["answer"],
            "Python is a programming language."
        )
        self.assertEqual(len(result["results"]), 1)
        mock_post.assert_called_once()


if __name__ == "__main__":
    unittest.main()

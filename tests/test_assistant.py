import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.assistant import GeminiAssistant


class TestGeminiAssistant(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.memory_path = Path(self.temp_dir.name) / "conversation.json"

        self.assistant = GeminiAssistant()
        self.assistant.memory.file_path = self.memory_path
        self.assistant.memory.history = []
        self.assistant.memory.save()

    def tearDown(self):
        self.temp_dir.cleanup()

    @patch("app.assistant.client.interactions.create")
    def test_gemini_failure_rolls_back_user_message(self, mock_create):
        mock_create.side_effect = RuntimeError("Simulated Gemini failure")

        with self.assertRaises(RuntimeError):
            self.assistant.ask("Explain neural networks")

        self.assertEqual(self.assistant.memory.get_history(), [])


if __name__ == "__main__":
    unittest.main()

import json
import tempfile
import unittest
from pathlib import Path

from app.memory import ConversationMemory


class TestConversationMemory(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "conversation.json"
        self.memory = ConversationMemory(file_path=self.file_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_messages(self):
        self.memory.add_user_message("Hello")
        self.memory.add_assistant_message("Hi there!")

        history = self.memory.get_history()

        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["role"], "user")
        self.assertEqual(history[0]["content"], "Hello")
        self.assertEqual(history[1]["role"], "assistant")
        self.assertEqual(history[1]["content"], "Hi there!")

    def test_persistence(self):
        self.memory.add_user_message("Remember this")

        new_memory = ConversationMemory(file_path=self.file_path)

        self.assertEqual(
            new_memory.get_history()[0]["content"],
            "Remember this"
        )

    def test_clear_memory(self):
        self.memory.add_user_message("Temporary message")
        self.memory.clear()

        self.assertEqual(self.memory.get_history(), [])

        with self.file_path.open("r", encoding="utf-8") as file:
            self.assertEqual(json.load(file), [])

    def test_remove_last_unanswered_user_message(self):
        self.memory.add_user_message("Unanswered question")
        self.memory.remove_last_user_message()

        self.assertEqual(self.memory.get_history(), [])

    def test_max_messages_limit(self):
        memory = ConversationMemory(
            file_path=self.file_path,
            max_messages=3
        )

        memory.add_user_message("Message 1")
        memory.add_assistant_message("Message 2")
        memory.add_user_message("Message 3")
        memory.add_assistant_message("Message 4")

        self.assertEqual(len(memory.get_history()), 3)
        self.assertEqual(
            memory.get_history()[-1]["content"],
            "Message 4"
        )


if __name__ == "__main__":
    unittest.main()
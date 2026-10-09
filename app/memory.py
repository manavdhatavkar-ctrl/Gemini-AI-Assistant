import json
from pathlib import Path


class ConversationMemory:
    def __init__(
        self,
        file_path="data/conversation.json",
        max_messages=20
    ):
        self.file_path = Path(file_path)
        self.max_messages = max_messages

        # Create the data directory if it doesn't exist
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        # Load existing conversation history
        self.history = self.load()

    def load(self):
        """Load conversation history from JSON file."""

        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    def save(self):
        """Save conversation history to JSON file."""

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(
                self.history,
                file,
                indent=4,
                ensure_ascii=False
            )

    def add_user_message(self, message):
        self.history.append({
            "role": "user",
            "content": message
        })

        self.history = self.history[-self.max_messages:]

        self.save()

    def add_assistant_message(self, message):
        self.history.append({
            "role": "assistant",
            "content": message
        })

        self.history = self.history[-self.max_messages:]

        self.save()

    def remove_last_user_message(self):
        """Remove the latest user message if it has no assistant response."""

        if (
            self.history
            and self.history[-1]["role"] == "user"
        ):
            self.history.pop()
            self.save()

    def get_history(self):
        return self.history

    def clear(self):
        self.history = []
        self.save()
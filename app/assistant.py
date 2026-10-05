from app.gemini_client import client
from app.memory import ConversationMemory


class GeminiAssistant:
    def __init__(self):
        self.memory = ConversationMemory()

    def ask(self, user_input):
        self.memory.add_user_message(user_input)

        conversation = ""

        for message in self.memory.get_history():
            role = "User" if message["role"] == "user" else "Assistant"
            conversation += f"{role}: {message['content']}\n"

        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=conversation,
        )

        response = interaction.output_text

        self.memory.add_assistant_message(response)

        return response
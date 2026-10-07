from app.gemini_client import client
from app.memory import ConversationMemory
from app.search import SearchService


class GeminiAssistant:
    def __init__(self):
        self.memory = ConversationMemory()
        self.search_service = SearchService()

    def ask(self, user_input):
        self.memory.add_user_message(user_input)

        # Check whether real-time information is needed
        realtime_data = None

        query_lower = user_input.lower()

        if (
            "bitcoin" in query_lower
            or "btc" in query_lower
            or ("weather" in query_lower and "mumbai" in query_lower)
        ):
            realtime_data = self.search_service.search(user_input)

        # Build conversation context
        conversation = ""

        for message in self.memory.get_history():
            role = "User" if message["role"] == "user" else "Assistant"
            conversation += f"{role}: {message['content']}\n"

        # Add real-time information to Gemini's context
        if realtime_data:
            conversation += (
                "\nReal-time information retrieved from an external API:\n"
                f"{realtime_data}\n"
            )

        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=conversation,
        )

        response = interaction.output_text

        self.memory.add_assistant_message(response)

        return response
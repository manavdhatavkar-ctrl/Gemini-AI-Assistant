from app.gemini_client import client
from app.memory import ConversationMemory
from app.router import QueryRouter
from app.search import SearchService


class GeminiAssistant:
    def __init__(self):
        self.memory = ConversationMemory()
        self.search_service = SearchService()
        self.router = QueryRouter()

    def ask(self, user_input):
        self.memory.add_user_message(user_input)

        # Determine the type of query
        query_type = self.router.route(user_input)

        # Retrieve real-time information when required
        realtime_data = None

        if query_type in ["bitcoin", "weather"]:
            realtime_data = self.search_service.search(user_input)

        elif query_type == "web":
            realtime_data = self.search_service.web_search(user_input)

        # Build conversation context
        conversation = ""

        for message in self.memory.get_history():
            role = "User" if message["role"] == "user" else "Assistant"
            conversation += f"{role}: {message['content']}\n"

        # Add real-time information to Gemini's context
        if realtime_data:
            conversation += (
                "\n\n--- EXTERNAL REAL-TIME INFORMATION ---\n"
                "The following information was retrieved from an external "
                "data source. Use it as reference information when answering "
                "the user's question.\n\n"
                f"{realtime_data}\n"
                "\n--- END EXTERNAL INFORMATION ---\n"
            )
            
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=conversation,
        )

        response = interaction.output_text

        self.memory.add_assistant_message(response)

        return response
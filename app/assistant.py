from app.gemini_client import client
from app.memory import ConversationMemory
from app.router import QueryRouter
from app.search import SearchService


class GeminiAssistant:
    def __init__(self):
        self.memory = ConversationMemory()
        self.search_service = SearchService()
        self.router = QueryRouter()

        # Store sources from the latest web search
        self.last_sources = []

        # Store the provider used for real-time information
        self.last_data_source = None

    def ask(self, user_input):
        self.memory.add_user_message(user_input)

        # Determine the type of query
        query_type = self.router.route(user_input)

        # Reset external information metadata for every new query
        self.last_sources = []
        self.last_data_source = None

        # Retrieve real-time information when required
        realtime_data = None

        if query_type == "bitcoin":

            realtime_data = self.search_service.search(user_input)

            self.last_data_source = "₿ CoinGecko"


        elif query_type == "weather":

            realtime_data = self.search_service.search(user_input)

            self.last_data_source = "🌤️ Open-Meteo"


        elif query_type == "web":

            search_data = self.search_service.web_search(user_input)

            # Extract the answer for Gemini
            realtime_data = search_data.get("answer", "")

            # Store web sources separately for the UI
            self.last_sources = search_data.get("results", [])

            self.last_data_source = "🌐 Tavily Web Search"

        # Build conversation context
        conversation = ""

        for message in self.memory.get_history():

            role = "User" if message["role"] == "user" else "Assistant"

            conversation += (
                f"{role}: {message['content']}\n"
            )

        # Add real-time information to Gemini's context
        if realtime_data:

            conversation += (
                "\n\n--- EXTERNAL REAL-TIME INFORMATION ---\n"
                "The following information was retrieved from an "
                "external data source. Use it as reference information "
                "when answering the user's question.\n\n"
                f"{realtime_data}\n"
                "\n--- END EXTERNAL INFORMATION ---\n"
            )

        try:
            interaction = client.interactions.create(
                model="gemini-3.5-flash-lite",
                input=conversation,
            )

            response = interaction.output_text

        except Exception:
            self.memory.remove_last_user_message()
            raise

        self.memory.add_assistant_message(response)

        return response
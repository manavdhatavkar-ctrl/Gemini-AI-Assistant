from google.genai import errors

from app.gemini_client import client
from app.memory import ConversationMemory


def main():
    memory = ConversationMemory()

    print("Gemini AI Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        memory.add_user_message(user_input)

        try:
            # Build conversation context
            conversation = ""

            for message in memory.get_history():
                role = "User" if message["role"] == "user" else "Assistant"
                conversation += f"{role}: {message['content']}\n"

            interaction = client.interactions.create(
                model="gemini-3.5-flash-lite",
                input=conversation,
            )

            response = interaction.output_text

            print("Gemini:", response)
            print()

            memory.add_assistant_message(response)

        except errors.APIError as e:
            print("Gemini API error:", e)


if __name__ == "__main__":
    main()
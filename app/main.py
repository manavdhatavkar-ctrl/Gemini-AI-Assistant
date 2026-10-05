from google.genai import errors

from app.assistant import GeminiAssistant


def main():
    assistant = GeminiAssistant()

    print("Gemini AI Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = assistant.ask(user_input)

            print("Gemini:", response)
            print()

        except errors.APIError as e:
            print("Gemini API error:", e)


if __name__ == "__main__":
    main()
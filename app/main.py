from google.genai import errors

from app.gemini_client import client


def main():
    print("Gemini AI Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            interaction = client.interactions.create(
                model="gemini-3.5-flash-lite",
                input=user_input,
            )

            print("Gemini:", interaction.output_text)
            print()

        except errors.APIError as e:
            print("Gemini API error:", e)


if __name__ == "__main__":
    main()
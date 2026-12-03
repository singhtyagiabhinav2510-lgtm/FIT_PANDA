
from src.workout.gemini_chatbot import send_message

print("\n====================================")
print("       FIT PANDA - GEMINI AI")
print("====================================")
print("Type 'exit' to stop the chatbot.")

previous_id = None

while True:
    user_message = input("\nYou: ").strip()

    if user_message.lower() == "exit":
        print("\nChat ended.")
        break

    if not user_message:
        continue

    try:
        print("\nFit Panda AI is thinking...")

        response, previous_id = send_message(
            user_message,
            previous_interaction_id=previous_id
        )

        print("\nFit Panda AI:")
        print(response)

    except Exception as error:
        print("\nGemini Error:")
        print(type(error).__name__, error)

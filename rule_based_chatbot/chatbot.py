# Simple Rule-Based Chatbot
# Beginner-friendly chatbot using if/elif conditions.

def get_response(message):
    message = message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hello! How can I help you?"
    elif "your name" in message:
        return "I am a simple Python rule-based chatbot."
    elif "how are you" in message:
        return "I am doing well. Thank you!"
    elif "help" in message:
        return "You can greet me, ask my name, or say bye."
    elif message in ("bye", "exit", "quit"):
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I do not understand that. Please try another message."


def main():
    print("Simple Rule-Based Chatbot")
    print("Type 'bye' to exit.")
    while True:
        user_message = input("You: ")
        response = get_response(user_message)
        print("Bot:", response)
        if user_message.lower().strip() in ("bye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()

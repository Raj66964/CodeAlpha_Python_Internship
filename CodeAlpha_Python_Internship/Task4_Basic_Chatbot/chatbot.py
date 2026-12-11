"""CodeAlpha Task 4: Simple rule-based chatbot."""


def get_response(message):
    """Return a predefined response for a recognized message."""
    message = message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks! How can I help you today?"
    elif message in ("what is your name", "what is your name?"):
        return "I'm CodeAlpha Bot, a simple Python chatbot."
    elif message in ("help", "what can you do"):
        return "I can respond to greetings, tell you my name, and say goodbye."
    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can do."


def main():
    print("\n=== CODEALPHA BASIC CHATBOT ===")
    print("Start chatting. Type 'bye' to end the conversation.")

    while True:
        user_message = input("You: ")
        response = get_response(user_message)
        print("Bot:", response)

        if user_message.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()

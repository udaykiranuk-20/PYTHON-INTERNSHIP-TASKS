"""Basic rule-based chatbot using if-elif and a loop."""


def get_reply(message):
    """Return a predefined reply for the user's message."""
    message = message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple chatbot."
    elif message == "help":
        return "Try: hello, how are you, what is your name, bye"
    elif message in ("bye", "goodbye", "exit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' for ideas."


def main():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Chatbot:", reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    main()

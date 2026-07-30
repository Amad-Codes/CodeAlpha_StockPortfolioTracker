
import random

# Words that will end the conversation
EXIT_WORDS = ["bye", "goodbye", "exit", "quit"]


def get_response(user_input):
    """
    Takes the user's message and returns a matching chatbot reply.
    Uses if-elif keyword matching, with multiple possible replies
    per category for a more natural feel.
    """
    user_input = user_input.lower().strip()

    if "hello" in user_input or "hi" in user_input:
        options = ["Hi there!", "Hello! How can I help?", "Hey! Good to see you."]
        return random.choice(options)

    elif "how are you" in user_input:
        options = ["I'm fine, thanks! How about you?", "Doing great, thanks for asking!"]
        return random.choice(options)

    elif "your name" in user_input:
        return "I'm a simple chatbot, built for the CodeAlpha internship."

    elif "thank" in user_input:
        options = ["You're welcome!", "No problem at all!", "Anytime!"]
        return random.choice(options)

    elif any(word in user_input for word in EXIT_WORDS):
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I didn't understand that. Could you rephrase?"


def is_exit(user_input):
    """Checks if the user's message contains any exit keyword."""
    user_input = user_input.lower()
    return any(word in user_input for word in EXIT_WORDS)


def chat():
    """Runs the main chatbot conversation loop."""
    print("Chatbot: Hello! I'm your CodeAlpha chatbot.")
    print("Chatbot: Type 'bye', 'exit', or 'quit' anytime to end our conversation.\n")

    while True:
        user_input = input("You: ")

        if user_input.strip() == "":
            print("Chatbot: Please type something.\n")
            continue

        response = get_response(user_input)
        print(f"Chatbot: {response}\n")

        if is_exit(user_input):
            break


if __name__ == "__main__":
    chat()
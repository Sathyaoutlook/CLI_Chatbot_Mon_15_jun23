print('13.This is the Cli Chatbot')

def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "your name" in user_input:
        return "I'm a simple CLI chatbot."
    elif "how are you" in user_input:
        return "I'm just code, but I'm doing great!"
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day!"
    elif "help" in user_input:
        return "Try asking about my name, or just say hi!"
    else:
        return "Sorry, I don't understand that. Try something else."

def start_chat():
    print("🤖 CLI Chatbot at your service! (type 'bye' or 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['bye', 'exit']:
            print("Bot: Goodbye! 👋")
            break
        response = get_response(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    start_chat()

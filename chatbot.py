# chatbot.py

from responses import responses

def get_response(user_input):
    # Normalize input
    user_input = user_input.lower()
    return responses.get(user_input, responses["default"])

def main():
    print("Welcome to ChatBot! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "bye":
            print("ChatBot: Goodbye!")
            break
        response = get_response(user_input)
        print(f"ChatBot: {response}")

if __name__ == "__main__":
    main()

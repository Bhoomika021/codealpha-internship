def chatbot():
    print("Simple Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi there!")
        elif user_input == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")
        elif user_input == "what is your name":
            print("Bot: I'm a simple Python chatbot.")
        elif user_input == "help":
            print("Bot: You can say 'hello', 'how are you', or 'what is your name'.")
        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()
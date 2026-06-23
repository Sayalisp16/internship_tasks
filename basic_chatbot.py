def chatbot():
    print("=" * 40)
    print("WELCOME TO PYTHON CHATBOT")
    print("=" * 40)

    while True:
        user = input("\\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")
        elif user == "hi":
            print("Bot: Hello there!")
        elif user == "how are you":
            print("Bot: I am fine. Thank you!")
        elif user == "what is your name":
            print("Bot: My name is Python ChatBot.")
        elif user == "who created you":
            print("Bot: I was created using Python.")
        elif user == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()

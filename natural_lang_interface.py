
# Natural Language Interface

print("Welcome to Natural Language Interface!")
print("You can ask: hello, time, date, or bye")

while True:
    user = input("\nYou: ").lower()

    if "hello" in user or "hi" in user:
        print("Computer: Hello! How can I help you?")

    elif "your name" in user:
        print("Computer: I am a Python chatbot.")

    elif "how are you" in user:
        print("Computer: I am fine. Thank you!")

    elif "help" in user:
        print("Computer: I can greet you and answer simple questions.")

    elif "bye" in user or "exit" in user:
        print("Computer: Goodbye!")
        break

    else:
        print("Computer: Sorry, I don't understand.")

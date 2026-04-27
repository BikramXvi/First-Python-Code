print("🤖 Smart Chatbot Started (type 'bye' to exit)")

name = ""

while True:
    user_input = input("You: ")
    user_input = user_input.lower()

    # EXIT
    if "bye" in user_input:
        print("Bot: Goodbye! Have a great day!")
        break

    # GREETING
    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello there!")

    # ASK NAME
    elif "my name is" in user_input:
        name = user_input.replace("my name is", "")
        name = name.strip()
        print("Bot: Nice to meet you, " + name + "!")

    elif "your name" in user_input:
        print("Bot: I am your smart chatbot.")

    # HOW ARE YOU
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")

    # PERSONALIZED RESPONSE
    elif "who am i" in user_input:
        if name != "":
            print("Bot: You are " + name + "!")
        else:
            print("Bot: I don't know your name yet. Tell me!")

    # TIME (simple static example)
    elif "time" in user_input:
        print("Bot: I don't have real-time access, but it's always coding time 😄")

    # JOKE
    elif "joke" in user_input:
        print("Bot: Why did the computer go to the doctor? Because it caught a virus!")

    # HELP
    elif "help" in user_input:
        print("Bot: You can say things like hello, tell me your name, ask for a joke, etc.")

    # DEFAULT RESPONSE
    else:
        print("Bot: Hmm... I didn't understand that. Try something else!")
        
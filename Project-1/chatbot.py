print("=" * 50)
print("🤖 Welcome to DecodeBot!")
print("Rule-Based AI Chatbot")
print("Type 'exit' anytime to end the conversation.")
print("=" * 50)

while True:

    user = input("\nYou: ").lower().strip()

    if user == "hi" or user == "hello" or user == "hey":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is DecodeBot.")

    elif user == "who are you":
        print("Bot: I'm DecodeBot, a rule-based AI chatbot built using Python.")

    elif user == "who created you":
        print("Bot: I was created by Tooba Butt as Project 1 for the DecodeLabs AI Internship.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions using if-else logic.")

    elif user == "what is ai":
        print("Bot: AI (Artificial Intelligence) enables machines to perform tasks that normally require human intelligence.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language used for AI, web development, automation, and data science.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning is a branch of AI where computers learn patterns from data instead of being explicitly programmed.")

    elif user == "tell me a joke":
        print("Bot: Why do programmers prefer Python? Because it makes coding hiss-terically easy! 😄")

    elif user == "help":
        print("\nBot: You can ask me:")
        print("- hi")
        print("- hello")
        print("- how are you")
        print("- what is your name")
        print("- who are you")
        print("- who created you")
        print("- what can you do")
        print("- what is ai")
        print("- what is python")
        print("- what is machine learning")
        print("- tell me a joke")
        print("- thanks")
        print("- bye")
        print("- exit")

    elif user == "thanks" or user == "thank you":
        print("Bot: You're welcome! 😊")

    elif user == "bye" or user == "exit":
        print("Bot: Goodbye! Have a wonderful day!")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see the available commands.")
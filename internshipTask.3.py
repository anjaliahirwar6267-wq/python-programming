# Basic Chatbot

def chatbot(user_input):

    if user_input == "hello":
        return "Hi! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "what is your name":
        return "I am a Python Chatbot."

    elif user_input == "who created you":
        return "I was created using Python."

    elif user_input == "thank you":
        return "You're welcome!"

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


print("------- WELCOME TO CHATBOT -------")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower()

    response = chatbot(user)

    print("Bot:", response)
    if user == "bye":
        break
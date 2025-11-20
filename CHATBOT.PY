print("Chatbot: Hi! I'm your friendly chatbot. Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hello there! How are you?")
    elif "how are you" in user_input:
        print("Chatbot: I'm just a bunch of code, but I'm doing great!")
    elif "fine" in user_input or "good" in user_input:
        print("Chatbot: Nice to hear that!")
    elif "bye" in user_input:
        print("Chatbot: Goodbye! Have a nice day :)")
        break
    elif "name" in user_input:
        print("Chatbot: I'm PythonBot, made by you!")
    else:
        print("Chatbot: Sorry, I didn't understand that.")
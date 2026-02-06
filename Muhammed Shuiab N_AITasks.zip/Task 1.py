# Basic Text Chatbot using if-else

print("Chatbot: Hello! Type something to start chatting.")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    elif user_input in ["hi", "hello", "hey"]:
        print("Chatbot: Hello! How can I help you?")

    elif "name" in user_input:
        print("Chatbot: I am a simple Python chatbot.")

    elif "course" in user_input:
        print("Chatbot: I can help you learn basic Python programming.")

    elif "help" in user_input:
        print("Chatbot: You can ask me about my name, course, or just say hi.")

    else:
        print("Chatbot: Sorry, I did not understand that.")

# Multi-Intent Chatbot using if-elif-else

print("Chatbot: Welcome! I am here to help you.")
print("Type 'exit' or 'bye' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input in ["exit", "bye", "goodbye"]:
        print("Chatbot: Thank you for chatting. Goodbye!")
        break

    elif user_input in ["hi", "hello", "hey"]:
        print("Chatbot: Hello! How can I assist you today?")

    elif "course" in user_input or "courses" in user_input:
        print("Chatbot: We offer courses in Python, Web Development, Data Science, and AI.")

    elif "internship" in user_input:
        print("Chatbot: We provide internship programs with real-time projects and certificates.")

    elif "company" in user_input or "about" in user_input:
        print("Chatbot: We are a tech-focused company dedicated to skill development and training.")

    else:
        print("Chatbot: Sorry, I didn't understand that. Please try another question.")

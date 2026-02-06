# Mood Detection Chatbot using if-elif-else

print("Chatbot: Hello! Tell me how you are feeling today.")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Take care! See you soon.")
        break

    elif "happy" in user_input:
        print("Chatbot: That's great to hear! Keep smiling and enjoy your day.")

    elif "sad" in user_input:
        print("Chatbot: I'm sorry you're feeling sad. Stay strong—better days are ahead.")

    elif "stressed" in user_input or "stress" in user_input:
        print("Chatbot: Try taking a deep breath, listening to music, or going for a short walk.")

    elif "bored" in user_input:
        print("Chatbot: How about reading a book, learning a new skill, or watching a movie?")

    else:
        print("Chatbot: I understand. Tell me more about how you feel.")

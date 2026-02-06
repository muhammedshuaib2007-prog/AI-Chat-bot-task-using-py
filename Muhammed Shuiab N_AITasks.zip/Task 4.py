# FAQ Chatbot using if-elif-else

print("Chatbot: Hello! I can answer some common questions.")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Thank you! Goodbye.")
        break

    elif "what is ai" in user_input:
        print("Chatbot: AI stands for Artificial Intelligence. It enables machines to think and act like humans.")

    elif "what is web development" in user_input:
        print("Chatbot: Web Development is the process of creating websites and web applications.")

    elif "what is machine learning" in user_input:
        print("Chatbot: Machine Learning is a subset of AI that allows systems to learn from data and improve automatically.")

    elif "languages should i learn" in user_input:
        print("Chatbot: You should start with Python, then learn HTML, CSS, JavaScript, and SQL.")

    elif "internship duration" in user_input:
        print("Chatbot: The internship duration is usually between 1 to 3 months.")

    else:
        print("Chatbot: Sorry, I don't have an answer for that question.")

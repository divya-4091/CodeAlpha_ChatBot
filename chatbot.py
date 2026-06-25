
# CodeAlpha Internship
# Task 3: Chatbot
# Name: Pakina Divya Spandana

print("Welcome to Simple Chatbot!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! Nice to meet you.")
    
    elif user == "how are you":
        print("Bot: I'm doing great. How about you?")
    
    elif user == "what is your name":
        print("Bot: I am a Simple Chatbot.")
    
    elif user == "who created you":
        print("Bot: I was created as a Python project.")
    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")
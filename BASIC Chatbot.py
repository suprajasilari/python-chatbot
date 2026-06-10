# ==========================================
# CODEALPHA TASK 4 - BASIC CHATBOT
# Rule-Based Chatbot using Python
# ==========================================

import datetime

# ------------------------------------------
# Welcome Message
# ------------------------------------------

print("=" * 60)
print("           WELCOME TO SMART CHATBOT")
print("=" * 60)
print("Hello! I am a Python Rule-Based Chatbot.")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit the chatbot.")
print("=" * 60)

# ------------------------------------------
# Chat Statistics
# ------------------------------------------

user_name = ""
chat_count = 0

# ------------------------------------------
# Main Chat Loop
# ------------------------------------------

while True:

    user_input = input("\nYou: ").strip().lower()

    chat_count += 1

    # --------------------------------------
    # Greeting Responses
    # --------------------------------------

    if user_input in ["hi", "hello", "hey", "good morning", "good evening"]:

        print("Bot: Hello! Nice to meet you.")

    # --------------------------------------
    # Ask Name
    # --------------------------------------

    elif "my name is" in user_input:

        user_name = user_input.replace("my name is", "").strip()

        if user_name:
            print(f"Bot: Nice to meet you, {user_name.title()}!")
        else:
            print("Bot: Please tell me your name properly.")

    elif user_input == "what is my name":

        if user_name:
            print(f"Bot: Your name is {user_name.title()}.")
        else:
            print("Bot: I don't know your name yet.")

    # --------------------------------------
    # How Are You
    # --------------------------------------

    elif user_input in ["how are you", "how are you?"]:

        print("Bot: I am fine, thanks for asking!")

    # --------------------------------------
    # Time
    # --------------------------------------

    elif user_input == "time":

        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    # --------------------------------------
    # Date
    # --------------------------------------

    elif user_input == "date":

        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    # --------------------------------------
    # About Bot
    # --------------------------------------

    elif user_input == "who are you":

        print("Bot: I am a simple rule-based chatbot created using Python.")

    # --------------------------------------
    # Creator
    # --------------------------------------

    elif user_input == "who created you":

        print("Bot: I was created as part of a Python internship project.")

    # --------------------------------------
    # Thank You
    # --------------------------------------

    elif user_input in ["thanks", "thank you"]:

        print("Bot: You're welcome!")

    # --------------------------------------
    # Simple Math Operations
    # --------------------------------------

    elif user_input == "add":

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = num1 + num2

            print(f"Bot: Result = {result}")

        except ValueError:
            print("Bot: Please enter valid numbers.")

    elif user_input == "subtract":

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = num1 - num2

            print(f"Bot: Result = {result}")

        except ValueError:
            print("Bot: Please enter valid numbers.")

    elif user_input == "multiply":

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = num1 * num2

            print(f"Bot: Result = {result}")

        except ValueError:
            print("Bot: Please enter valid numbers.")

    elif user_input == "divide":

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if num2 == 0:
                print("Bot: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"Bot: Result = {result}")

        except ValueError:
            print("Bot: Please enter valid numbers.")

    # --------------------------------------
    # Help Command
    # --------------------------------------

    elif user_input == "help":

        print("\nAvailable Commands:")
        print("- hi")
        print("- hello")
        print("- how are you")
        print("- my name is <name>")
        print("- what is my name")
        print("- time")
        print("- date")
        print("- who are you")
        print("- who created you")
        print("- add")
        print("- subtract")
        print("- multiply")
        print("- divide")
        print("- thanks")
        print("- bye")

    # --------------------------------------
    # Chat Counter
    # --------------------------------------

    elif user_input == "chat count":

        print(f"Bot: Total messages exchanged: {chat_count}")

    # --------------------------------------
    # Exit Chatbot
    # --------------------------------------

    elif user_input in ["bye", "exit", "quit"]:

        print("\nBot: Goodbye! Have a great day.")
        print("Bot: Thank you for chatting with me.")
        break

    # --------------------------------------
    # Unknown Input
    # --------------------------------------

    else:

        print("Bot: Sorry, I don't understand that command.")
        print("Bot: Type 'help' to see available commands.")

# ------------------------------------------
# End Message
# ------------------------------------------

print("\n" + "=" * 60)
print("             CHATBOT SESSION ENDED")
print("=" * 60)

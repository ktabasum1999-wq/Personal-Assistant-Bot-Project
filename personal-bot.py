import datetime
import random

# Simple Personal Assistant Bot

quotes = [
    "Believe in yourself!",
    "Every day is a new beginning.",
    "Success is the sum of small efforts.",
    "You are stronger than you think."
]

print("🟢 Welcome to Tabasum's Personal Assistant Bot!")
name = input("What is your name? ")

print(f"Hello {name}! How can I help you today?")

while True:
    user_input = input("\nType something (or 'exit' to quit): ").lower()

    if user_input == "exit":
        print("Goodbye! Have a great day! 😊")
        break

    elif "time" in user_input:
        now = datetime.datetime.now()
        print("Current time:", now.strftime("%I:%M %p"))

    elif "quote" in user_input or "motivate" in user_input:
        print("✨ Motivational Quote:", random.choice(quotes))

    elif "how are you" in user_input:
        print("I’m great! Ready to help you anytime 😊")

    elif "your name" in user_input:
        print("I am Tabasum's Python Assistant Bot 🤖")

    else:
        print("Sorry, I didn't understand that. Try 'time' or 'quote'.")

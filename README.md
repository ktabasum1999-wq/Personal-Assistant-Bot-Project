Personal Assistant Text Bot (Python)

A simple and beginner-friendly console-based personal assistant bot built using Python.
This bot interacts with the user, tells the current time, gives motivational quotes, responds to greetings, and more.
Perfect mini-project for beginners and an excellent addition to your GitHub portfolio.
Features

 Greets the user

 Tells the current system time

 Displays random motivational quotes

 Responds to “How are you?”

 Introduces itself

 Exits when the user types exit

 Handles unknown commands politely
 Project Structure
personal-assistant-bot/
│
├── personal_assistant_bot.py
└── README.md
How It Works

The bot keeps running inside a loop until the user types exit.
It uses:

datetime → for current time

random → for generating random quotes

Simple if-else → for responding to user inputs
How to Run the Project

Install Python (if not already installed)

Download or clone this project

Open the folder in VS Code / PyCharm / Terminal

Run the file:

python personal_assistant_bot.py
Example Output
🟢 Welcome to Tabasum's Personal Assistant Bot!
What is your name? Tabasum
Hello Tabasum! How can I help you today?

Type something (or 'exit' to quit): time
Current time: 09:15 PM

Type something: quote
✨ Motivational Quote: You are stronger than you think.

Type something: exit
Goodbye! Have a great day! 😊

🧩 Technologies Used

Python 3

datetime module

random module

Basic console I/O

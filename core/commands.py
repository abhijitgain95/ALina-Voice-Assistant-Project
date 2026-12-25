
import os
import platform
import subprocess
import webbrowser
from datetime import datetime


class CommandHandler:

    def __init__(self):
        self.system = platform.system().lower()

    def execute(self, command):

        command = command.lower().strip()

        # Greeting
        if any(word in command for word in ["hello", "hi", "hey"]):
            return "Hello! I am Alina. How can I help you?"

        # Time
        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"

        # Date
        elif "date" in command:
            current_date = datetime.now().strftime("%d %B %Y")
            return f"Today's date is {current_date}"

        # Open Google
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            return "Opening Google."

        # Open YouTube
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            return "Opening YouTube."

        # Open GitHub
        elif "open github" in command:
            webbrowser.open("https://github.com")
            return "Opening GitHub."

        # Search Google
        elif command.startswith("search "):
            query = command.replace("search ", "", 1)
            url = "https://www.google.com/search?q=" + query.replace(" ", "+")
            webbrowser.open(url)
            return f"Searching Google for {query}"

        # Open calculator (Windows desktop)
        elif "open calculator" in command:

            if self.system == "windows":
                os.system("start calc")
                return "Opening Calculator."

            return "Calculator command is currently available on Windows only."

        # Open Notepad (Windows desktop)
        elif "open notepad" in command:

            if self.system == "windows":
                os.system("start notepad")
                return "Opening Notepad."

            return "Notepad command is currently available on Windows only."

        # Help
        elif "help" in command:
            return self.show_help()

        else:
            return "Sorry, I don't understand that command yet."

    def show_help(self):

        commands = [
            "Hello / Hi",
            "What is the time?",
            "What is the date?",
            "Open Google",
            "Open YouTube",
            "Open GitHub",
            "Search Python tutorials",
            "Open Calculator",
            "Open Notepad",
            "Help"
        ]

        return "Here are the commands I can perform:\n" + "\n".join(commands)

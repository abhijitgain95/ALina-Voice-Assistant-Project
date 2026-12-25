
"""
ALINA AI - Main Assistant Controller
"""

from core.commands import CommandHandler
from ai.intelligence import AIIntelligence


class AlinaAssistant:

    def __init__(self):
        self.command_handler = CommandHandler()
        self.ai = AIIntelligence()

        print("ALINA AI initialized successfully!")

    def process_message(self, message):

        if not message:
            return "Please tell me how I can help you."

        message = message.strip()

        # Handle exit-related messages
        if message.lower() in ["exit", "quit", "goodbye"]:
            return "Goodbye! Have a great day."

        # Process system and device commands
        command_response = self.command_handler.execute(message)

        if command_response is not None:
            return command_response

        # Send remaining messages to AI
        if self.ai.is_enabled():
            return self.ai.get_response(message)

        return (
            "I am still learning! This command is not available yet. "
            "Please try another command."
        )

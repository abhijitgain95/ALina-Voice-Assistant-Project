
import json
import os
from datetime import datetime


class MemoryManager:

    def __init__(self, memory_file="data/memory.json"):

        self.memory_file = memory_file

        os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)

        if not os.path.exists(self.memory_file):
            self.save_memory([])

    def load_memory(self):

        try:
            with open(self.memory_file, "r", encoding="utf-8") as file:
                return json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_memory(self, memory):

        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(memory, file, indent=4, ensure_ascii=False)

    def add_conversation(self, user_message, assistant_response):

        memory = self.load_memory()

        conversation = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user": user_message,
            "assistant": assistant_response
        }

        memory.append(conversation)

        self.save_memory(memory)

    def get_history(self, limit=10):

        memory = self.load_memory()

        return memory[-limit:]

    def clear_memory(self):

        self.save_memory([])

    def search_memory(self, keyword):

        memory = self.load_memory()

        keyword = keyword.lower()

        results = []

        for conversation in memory:

            if (
                keyword in conversation["user"].lower()
                or keyword in conversation["assistant"].lower()
            ):
                results.append(conversation)

        return results

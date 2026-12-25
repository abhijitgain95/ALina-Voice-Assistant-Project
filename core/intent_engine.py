
class IntentEngine:

    def __init__(self):
        self.intents = {
            "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
            "time": ["time", "current time"],
            "date": ["date", "today's date", "what day"],
            "open_google": ["open google", "launch google"],
            "open_youtube": ["open youtube", "launch youtube"],
            "open_github": ["open github", "launch github"],
            "open_calculator": ["open calculator", "launch calculator"],
            "open_notepad": ["open notepad", "launch notepad"],
            "search": ["search", "google"],
            "help": ["help", "what can you do"]
        }

    def detect_intent(self, message):

        message = message.lower().strip()

        for intent, keywords in self.intents.items():

            for keyword in keywords:

                if keyword in message:
                    return {
                        "intent": intent,
                        "confidence": 1.0,
                        "query": message
                    }

        return {
            "intent": "unknown",
            "confidence": 0.0,
            "query": message
        }

    def get_supported_intents(self):

        return list(self.intents.keys())

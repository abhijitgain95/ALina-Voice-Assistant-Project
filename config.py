
"""
ALINA AI - Configuration
"""

import os
import sys

# Application details
APP_NAME = "ALINA AI"
APP_VERSION = "1.0.0"
APP_AUTHOR = "ALINA"

# Detect the running platform
def detect_platform():
    if (
        "ANDROID_ARGUMENT" in os.environ
        or "ANDROID_ROOT" in os.environ
    ):
        return "android"

    if sys.platform in ("win32", "darwin", "linux"):
        return "desktop"

    return "unknown"


PLATFORM = detect_platform()

# Application settings
DEBUG = True
VOICE_ENABLED = False
AI_ENABLED = False

# Assistant settings
ASSISTANT_NAME = "Alina"
WAKE_WORD = "alina"

DEFAULT_GREETING = (
    "Hello! I am Alina, your personal AI assistant. "
    "How can I help you?"
)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database paths
DATABASE_DIR = os.path.join(BASE_DIR, "database")

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "alina.db"
)

MOCK_CONTACTS_PATH = os.path.join(
    DATABASE_DIR,
    "mock_contacts.json"
)

# Create database directory if it doesn't exist
os.makedirs(DATABASE_DIR, exist_ok=True)

# AI API key
# Keep your API key in an environment variable.
# Never hardcode your secret API key here.
AI_API_KEY = os.getenv("ALINA_AI_API_KEY", "")

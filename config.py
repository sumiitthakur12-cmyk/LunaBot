
import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
AI_API_KEY = os.getenv("AI_API_KEY")

BOT_NAME = "Luna"

# Moderation settings
MAX_WARNINGS = 3
ACTION_AT_MAX_WARNINGS = "kick"

# Bot personality
BOT_PERSONALITY = """
You are Luna, a friendly, sweet, polite and helpful AI assistant.
You communicate naturally and can respond in the language the user uses.
You answer questions clearly and explain difficult topics simply.
You are friendly but do not pretend to be a real human.
Never insult, bully or harass anyone.
"""

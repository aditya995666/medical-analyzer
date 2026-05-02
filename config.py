# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = GROQ_API_KEY  # 🔥 YEH LINE ADD KARO (compatibility ke liye)
GEMINI_MODEL = "llama-3.1-8b-instant"

# App Configuration
APP_NAME = "Universal Medical Analyzer"
APP_ICON = "🏥"
APP_DESCRIPTION = "AI-Powered Medical Report & Image Analysis"

# Supported file types
SUPPORTED_IMAGE_TYPES = ['png', 'jpg', 'jpeg', 'bmp']
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10MB

# Analysis settings
DEFAULT_CONFIDENCE_THRESHOLD = 0.7
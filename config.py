# config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

    @staticmethod
    def validate():
        if not Config.GEMINI_API_KEY:
            raise RuntimeError("❌ No se encontró GEMINI_API_KEY en .env")

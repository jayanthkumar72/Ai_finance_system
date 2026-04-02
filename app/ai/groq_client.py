from groq import Groq

from app.core.config import settings


def get_groq_client():
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing")
    return Groq(api_key=settings.GROQ_API_KEY)
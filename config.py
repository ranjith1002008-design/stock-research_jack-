
import os
from dotenv import load_dotenv

load_dotenv()

PROVIDER_DEFAULTS = {
    "Groq": {
        "model": "llama-3.3-70b-versatile",
        "env_key": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1",
    },
    "OpenAI": {
        "model": "gpt-4o-mini",
        "env_key": "OPENAI_API_KEY",
        "base_url": None,
    },
    "Gemini": {
        "model": "gemini-2.0-flash",
        "env_key": "GEMINI_API_KEY",
        "base_url": None,
    },
    "OpenRouter": {
        "model": "meta-llama/llama-3.3-70b-instruct",
        "env_key": "OPENROUTER_API_KEY",
        "base_url": "https://openrouter.ai/api/v1",
    },
    "Ollama": {
        "model": "llama3.1",
        "env_key": None,
        "base_url": "http://localhost:11434/v1",
    },
}


def get_api_key(provider):
    config = PROVIDER_DEFAULTS.get(provider)

    if not config:
        return None

    env_key = config.get("env_key")

    if not env_key:
        return None

    return os.getenv(env_key)


def get_provider_config(provider):
    return PROVIDER_DEFAULTS.get(provider, {})

import os

from dotenv import load_dotenv

load_dotenv()

AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_BASE_URL = os.getenv("AI_BASE_URL", "")
AI_MODEL = os.getenv("AI_MODEL", "")
AI_TIMEOUT_SECONDS = float(os.getenv("AI_TIMEOUT_SECONDS", "20"))


def check_settings() -> None:
    missing = [
        name
        for name, value in (
            ("AI_API_KEY", AI_API_KEY),
            ("AI_BASE_URL", AI_BASE_URL),
            ("AI_MODEL", AI_MODEL),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            f"Faltan variables en el archivo .env: {', '.join(missing)}"
        )
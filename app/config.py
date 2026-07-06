from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    APP_NAME = "Ride AI Agent"
    VERSION = "1.0.0"

    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", 8000))

    GROK_API_KEY = os.getenv("GROK_API_KEY")
    ORS_API_KEY = os.getenv("ORS_API_KEY")


settings = Settings()
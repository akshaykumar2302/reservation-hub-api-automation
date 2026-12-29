
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "BASE_URL",
    "https://restful-booker.herokuapp.com"
).rstrip("/")

BOOKER_USERNAME = os.getenv("BOOKER_USERNAME", "admin")
BOOKER_PASSWORD = os.getenv("BOOKER_PASSWORD", "password123")

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))

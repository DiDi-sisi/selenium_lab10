import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
    BROWSER_NAME = os.getenv("BROWSER_NAME", "chrome")
    TIMEOUT = int(os.getenv("TIMEOUT", "10"))
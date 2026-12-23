import os
from dotenv import load_dotenv

load_dotenv()

AUTH_URL = os.getenv("AUTH_URL")
ACCOUNTS_URL = os.getenv("ACCOUNTS_URL")
PAYMENT_URL = os.getenv("PAYMENT_URL")

def get_credentials():
    return os.getenv("FINVERSE_USER"), os.getenv("FINVERSE_PASSWORD")

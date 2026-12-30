import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    USERNAME = os.getenv("TEST_USERNAME", "standard_user")
    PASSWORD = os.getenv("TEST_PASSWORD", "secret_sauce")

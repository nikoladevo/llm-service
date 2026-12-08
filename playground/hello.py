import os
import sys

from dotenv import load_dotenv

load_dotenv()

print("Привет, llm-service!")
print("Python:", sys.version_info.major, sys.version_info.minor)
print("APP_ENV =", os.getenv("APP_ENV", "не задано"))
print("GREETING =", os.getenv("GREETING"))

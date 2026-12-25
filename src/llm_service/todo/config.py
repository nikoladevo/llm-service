import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DATA_FILE = Path(__file__).parent / os.getenv("TODO_FILE", "tasks.json")

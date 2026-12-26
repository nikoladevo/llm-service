"""Настройки проекта"""

import os
from pathlib import Path

DATA_FILE = Path(__file__).parent / os.getenv("TODO_FILE", "tasks.json")

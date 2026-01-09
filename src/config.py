from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DB_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'data' / 'carbon.db'}")
CLIMATIQ_API_KEY = os.getenv("CLIMATIQ_API_KEY", "")

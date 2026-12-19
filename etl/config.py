import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = Path(os.getenv("RAW_DATA_PATH", ROOT.parent / "data" / "housing_listings_demo.csv"))
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", ROOT / "output"))
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./output/habitat.db")

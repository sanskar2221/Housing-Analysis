import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

_default_data = ROOT / "data" / "housing_listings_demo.csv"
RAW_DATA_PATH = Path(os.getenv("RAW_DATA_PATH", str(_default_data))).expanduser()
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", str(ROOT / "output"))).expanduser()
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{(OUTPUT_DIR / 'habitat.db').as_posix()}"
)

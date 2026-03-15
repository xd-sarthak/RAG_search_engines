import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "movies.json"
STOPWORDS_PATH = PROJECT_ROOT / "data" / "stopwords.txt"

def load_movies() -> list[dict]:
    """Load movies from the JSON file."""
    with open(DATA_PATH, "r") as f:
        movies = json.load(f)
    return movies["movies"]

def load_stopwords():
    with open(STOPWORDS_PATH, "r") as f:
        stopwords = [line.strip() for line in f if line.strip()]
    return stopwords

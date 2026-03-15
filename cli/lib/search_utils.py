import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "movies.json"

def load_movies() -> list[dict]:
    """Load movies from the JSON file."""
    with open(DATA_PATH, "r") as f:
        movies = json.load(f)
    return movies["movies"]

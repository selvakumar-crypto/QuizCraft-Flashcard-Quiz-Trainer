import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DECKS_FILE = BASE_DIR / "decks.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_decks():
    with DECKS_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    from models import Deck
    return [Deck(item["name"], item["questions"]) for item in data["decks"]]


def load_progress():
    try:
        with PROGRESS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        # Create an empty progress file on the first run.
        empty_progress = {}
        save_progress(empty_progress)
        return empty_progress


def save_progress(progress):
    with PROGRESS_FILE.open("w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_result(progress, player, result):
    player_data = progress.setdefault(player, {})
    deck_data = player_data.setdefault(result["deck"], {
        "attempts": 0,
        "best_score": 0,
        "history": [],
        "mistakes": []
    })

    deck_data["attempts"] += 1
    deck_data["best_score"] = max(deck_data["best_score"], result["score"])

    deck_data["history"].append({
        "score": result["score"],
        "total": result["total"],
        "date": datetime.now().isoformat(timespec="seconds")
    })

    # Keep a list of questions answered incorrectly for practice mode.
    deck_data["mistakes"] = result["wrong_questions"]

    save_progress(progress)

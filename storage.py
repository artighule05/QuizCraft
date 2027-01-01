import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DECKS_FILE = BASE_DIR / "decks.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_decks():
    with DECKS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_progress():
    if not PROGRESS_FILE.exists():
        save_progress({})
        return {}

    try:
        with PROGRESS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(progress):
    with PROGRESS_FILE.open("w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_result(name, result):
    progress = load_progress()
    progress.setdefault(name, {})
    progress[name].setdefault(result["deck"], [])
    progress[name][result["deck"]].append(result)
    save_progress(progress)


def show_stats(name):
    progress = load_progress()

    if name not in progress or not progress[name]:
        print("\nNo quiz attempts found.")
        return

    print("\n===== YOUR QUIZ STATS =====")

    for deck, attempts in progress[name].items():
        total_attempts = len(attempts)
        best_attempt = max(attempts, key=lambda item: item["score"])
        print(f"\nDeck: {deck}")
        print(f"Attempts: {total_attempts}")
        print(f"Best Score: {best_attempt['score']}/{best_attempt['total']}")

import json
from pathlib import Path as p

BASE_DIR = p(__file__).resolve().parent
punishment = BASE_DIR / "json (НЕ ОТКРЫВАТЬ)" / "punishment.json"
punishment.parent.mkdir(parents=True, exist_ok=True)

def _load_punishments():
    if not punishment.exists():
        return {}

    try:
        with open(punishment, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

punishments = _load_punishments()

def save():
    punishment.parent.mkdir(parents=True, exist_ok=True)
    with open(punishment, "w", encoding="utf-8") as f:
        json.dump(punishments, f, indent=4, ensure_ascii=False)
import json
from pathlib import Path as p

BASE_DIR = p(__file__).resolve().parent
infopath = BASE_DIR / "json (НЕ ОТКРЫВАТЬ)" / "info.json"
with open(infopath, "r", encoding="utf-8") as f:
    data = json.load(f)

class пути():
    USERS_DIR = p(BASE_DIR / "json (НЕ ОТКРЫВАТЬ)" / "users.json")
    TOKEN = data["tgimports"]["token"]
    OWNERID = data["userimports"]["owner_id"]
    GOODSOUND = p(BASE_DIR / "goodsound.wav")
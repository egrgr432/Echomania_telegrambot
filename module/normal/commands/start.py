import json
from божий_путеводитель import пути
from aiogram.types import Message
from pathlib import Path as p

BASE_DIR = p(__file__).resolve().parent
USERS_DIR = пути.USERS_DIR


# ? загрузить челиков
def load_users():
    if not USERS_DIR.exists():
        return {}

    try:
        with open(USERS_DIR, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


# * сохранить челиков
def save_users(users):
    USERS_DIR.parent.mkdir(parents=True, exist_ok=True)
    with open(USERS_DIR, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)
    return users


async def startcommand(message: Message):
    if not message.from_user or not message.from_user.username:
        return

    users = load_users()
    users[message.from_user.username.lower()] = message.chat.id
    save_users(users)

    await message.answer("даров\n"
                         "\n"
                         "я бот (ну впринципе неудивительно) и я ЭХОбот (и не только)\n"
                         "\n"
                         "я буду развиваться, ээ, хотя я забросил\n"
                         "\n"
                         "и меня вообще делал тот, кто сделал хагрида в тг, хагрида в дс, и вообще много чего другого")
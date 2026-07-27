import json
from божий_путеводитель import пути
from aiogram import Bot
from aiogram.types import Message

USERS_DIR = пути.USERS_DIR

def load_users():
    if not USERS_DIR.exists():
        return {}

    try:
        with open(USERS_DIR, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

# ЭХО (к челу в базе)
async def echo_to_person_command(message: Message, bot: Bot):
    if message.text is None:
        return

    args = message.text.split(maxsplit=2)

    if len(args) < 3:
        return

    username = args[1].lstrip("@").lower()
    text = args[2]

    users = load_users()
    chat_id = users.get(username)

    if not chat_id:
        await message.answer("сорри, но у меня его в базе нет")
        return

    try:
        if chat_id == 1610938118:
            await bot.send_message("сообщение от {0}".format(message.from_user.username))
            await bot.send_message(chat_id, text)
        else:
            await bot.send_message(chat_id, text)

        await message.answer("ну отправил!")
    except Exception as e:
        await message.answer(f"ошибка... вот сама ошибка:\n{e}")
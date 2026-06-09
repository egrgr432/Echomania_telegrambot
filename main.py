# інструмінтікі💀🗿🗿
import asyncio
import sys
import logging
import time
import json
import random
from pathlib import Path as p

# аиограмчик
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message, FSInputFile

# dir
BASE_DIR = p(__file__).resolve().parent
# jsonчик
infopath = BASE_DIR / "json (НЕ ОТКРЫВАТЬ)" / "info.json"
with open(infopath, "r", encoding="utf-8") as file:
    data = json.load(file)

# токены айди (хуй вам, нету тут токена)
TOKEN = data["tgimports"]["token"]
OWNER_ID = data["userimports"]["owner_id"]
# тоже dir, только другой
USERS_DIR = p(BASE_DIR / "json" / "users.json")
dp = Dispatcher()

# пасхалко 卍 卍 卍 卍 卍
HelloWorld = print
HelloWorld("print")

def load_users():
    if not USERS_DIR.exists():
        return {}
    
    with open(USERS_DIR, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_users(users):
    with open(USERS_DIR, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def sleep():
    time.sleep()



# приветствие (конечно через жопу, обижаете)
@dp.message(CommandStart())
async def startcommand(message: Message):
    if not message.from_user.username:
        return
        
    users = load_users()

    users[message.from_user.username.lower()] = message.chat.id

    users = save_users(users)

    await message.answer("даров\n"
                         "\n"
                         "я бот (ну впринципе неудивительно) и я ЭХОбот (ну и много чего тоже)\n"
                         "\n"
                         "я буду развиваться, ээ, добавлять новые команды (идеи кста пиши сюда @sybauvb)\n"
                         "\n"
                         "и меня вообще делал тот, кто сделал хагрида в тг, хагрида в дс, и вообще много чего")
    
# помощь
@dp.message(Command("help"))
async def help_command(message: Message):
    text = """
КОМАНДЫ ЭТОГО ХАЙПОВОГО БОТА😎👍

▶️/start — старт бота
📃/help — список всех команд (что ты щас используешь)
🤖/echobot — проверить отклик бота
🪙/echo_coin — бросить монетку
👨‍⚖️/kadyrov — кадыров
🍽/pelmeni — пельмешки в HD (может занять некоторое время)

📣ЭХО (здесь всё эхо)

🧍‍♂️🔊/echo "текст" — стандартное эхо в чате (пример: /echo хеллоу!)
🧍‍♂️🔊🧍‍♂️/echo_to_person @username "текст" — то же самое эхо, только другому человеку (если он /start написал) (пример: /echo_to_person @arina47646 хеллоу!)

СООБЩЕНИЯ-ТРИГГЕРЫ🎡🕶

1. "эхобот, ты эхобот?"
2. "эхобот, как дела?"
3. "эхобот, скинь мем, который поймут только программисты"
4. "@echomania_bot"

🚨ИСПОЛЬЗУЙТЕ ВСЁ БЕЗ ""! А ТО Я ЗНАЮ ВАС ТАКИХ!🚨

(дальше будут еще команды и триггеры, просто он пока развивается😝)
"""
    await message.answer(text)

# ЭХО (к челу в базе)
@dp.message(Command("echo_to_person"))
async def echo_to_person_command(message: Message, bot: Bot):
    args = message.text.split(maxsplit=2)

    if len(args) < 3:
        print("юзается: /echo_to_person @username сообщение")
        return
    
    username = args[1].lstrip("@").lower()
    text = args[2]

    users = load_users()

    chat_id = users.get(username)

    if not chat_id:
        await message.answer("сорри, но у меня его в базе нет")
        return
    
    try:
        await bot.send_message(chat_id, f"{text}")
        await message.answer("ну отправил!")

    except Exception as e:
        await message.answer(f"ошибка... вот сама ошибка (если шаришь):\n"
                             "{e}")
        
# эхо (только в чате)
@dp.message(Command("echo"))
async def echo_comamnd(message: Message, command: CommandObject):
    if not command.args:
        await message.answer("мне нужен текст после твоего /echo")
        return
    await message.answer(command.args)

# проверка бота
@dp.message(Command("echobot"))
async def botcommand(message: Message):
    a = [
          "у аппарата",
          "жалуйтесь",
          "слушаю",
          "на месте",
          "я тут",
          "LISTENING PROTOCOLS ACTIVATED"
    ]
    await message.answer(random.choice(a))

# кадыров
@dp.message(Command("kadyrov"))
async def kadyrov_command(message: Message):
    kadyrov = BASE_DIR / "resourses" / "images" / "kadyrov.png"
    photo = FSInputFile(kadyrov)
    await message.answer_photo(photo=photo)

# пельмени и шлепа
@dp.message(Command("pelmeni"))
async def pelmeni_command(message: Message):
    pelmeshki = BASE_DIR / "resourses" / "videos" / "pelmeni.mp4"
    video = FSInputFile(pelmeshki)
    await message.answer_video(video=video)

# id
@dp.message(Command("id"))
async def id_command(message: Message):
    await message.answer(f"id: {message.from_user.id}")

# монетка
@dp.message(Command("echo_coin"))
async def coin_command(message: Message):
    await message.answer("ну погнали")
    await message.answer_animation("https://cutt.ly/Ct1GIH9X")
    
    await asyncio.sleep(5)
    result = ["решка", "орел", "она взорвалась (иранская какая то монетка)"]
    await message.answer(random.choice(result))

@dp.message(Command("sleep"))
async def sleepcommand(message: Message):
    if message.from_user.id == 1610938118:
        await message.answer("ок")
        args = message.text.split(maxsplit=1)
        delay = args[1]
        await sleep(delay)
    else:
        await message.answer("иди ты нахуй, @{0}".format(message.from_user.username))

# сообщения триггеры
@dp.message()
async def triggers(message: Message):
    print(f"получил: {message.text}")
    if message.text.strip().lower() == "эхобот, ты эхобот?":
        await message.answer("ну да, {0}".format(message.from_user.full_name))
    elif message.text.strip().lower() == "эхобот, как дела?":
        await message.answer("ЫЫАظطخثغشضصقثغظطخثغشضصققغغظظخخثثشضصظطخثغشضصقثغظطخثغشضصققغغظظخخثثشضص")
        await asyncio.sleep(1)
        await message.answer("ну как видишь, {0}".format(message.from_user.full_name))
    elif message.text.strip().lower() == "@echomania_bot":
        await message.answer("мы не в дискорде, не надо меня пинговать")
    elif message.text.strip().lower() == "эхобот, скинь мем, который поймут только программисты":
        helloworld_print = BASE_DIR / "resourses" / "images" / "heloworld print.png"
        photo = FSInputFile(helloworld_print)
        await message.answer_photo(photo=photo)

# манини блядини
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

# run'им бота
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
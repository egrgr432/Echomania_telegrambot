# бот использует старую архитектуру dp, потому что мне лень роутер подключать
# бот использует удобные модульные хендлеры, что занимает оперативную память (наверно)
# python скрипт от egorik (тг: @sybauvb, дс: @egorimbaaaa)

# інструмінтікі💀🗿🗿
import asyncio
import sys
import logging
import json
from pathlib import Path as p
from SaveAndLoad import punishments, save
from colorama import init, Fore, Style

init(autoreset=True)


class ColorFormatter(logging.Formatter):
    COLORS = {
        "DEBUG": Fore.CYAN,      
        "INFO": Fore.GREEN,       
        "WARNING": Fore.YELLOW,    
        "ERROR": Fore.RED,      
        "CRITICAL": Fore.MAGENTA,   
    }

    def format(self, record):
        timestamp = f"{Fore.BLUE}[{self.formatTime(record, self.datefmt)}]{Style.RESET_ALL}"
        level_color = self.COLORS.get(record.levelname, Fore.WHITE)
        level = f"{level_color}[{record.levelname}]{Style.RESET_ALL}"
        message = record.getMessage()
        return f"{timestamp} | {level} | {message}"


logger = logging.getLogger("echomania")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(ColorFormatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)

# аиограмчик
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

# ВСЕ модули
from module.echo import echo_comamnd, echo_to_person_command, GRPMODE, entergroupmode, exitgroupmode, forward_any
from module.fun import kadyrov_command, coin_command, pelmeni_command, hackproc
from module.message_triggers import triggers
from module.normal import startcommand, help_command, id_command, botcommand, ping, shutcom, chatid

# dir
BASE_DIR = p(__file__).resolve().parent
# jsonчик
infopath = BASE_DIR / "json (НЕ ОТКРЫВАТЬ)" / "info.json"
with open(infopath, "r", encoding="utf-8") as file:
    data = json.load(file)

TOKEN = data["tgimports"]["token"]
dp = Dispatcher()

# приветствие (конечно через жопу, обижаете)
@dp.message(CommandStart())
async def start(message: Message):
    logger.info("Получена команда /start от @%s", message.from_user.username if message.from_user else "unknown")
    await startcommand(message)

# помощь
@dp.message(Command("help"))
async def helpcom(message: Message):
    logger.info("Получена команда /help от @%s", message.from_user.username if message.from_user else "unknown")
    await help_command(message)

# ЭХО (к челу в базе)
@dp.message(Command("echo_to_person"))
async def echotpcom(message: Message, bot: Bot):
    logger.info("Получена команда /echo_to_person от @%s", message.from_user.username if message.from_user else "unknown")
    await echo_to_person_command(message, bot)

# эхо (только в чате)
@dp.message(Command("echo"))
async def echocom(message: Message, command: CommandObject):
    logger.info("Получена команда /echo от @%s", message.from_user.username if message.from_user else "unknown")
    await echo_comamnd(message, command)

# вход grpmode
@dp.message(Command("enter_grpmode"))
async def entergrp(message: Message, command: CommandObject, state: FSMContext):
    logger.info("Вошли в grpmode!")
    await entergroupmode(message, command, state)

# выход grpmode
@dp.message(Command("exit_grpmode"))
async def exitgrp(message: Message, state: FSMContext):
    logger.info("Вышли из grpmode!")
    await exitgroupmode(message, state)

# переслать сообщение
@dp.message(GRPMODE.working)
async def forward(message: Message, state: FSMContext):
    logger.debug("Переслано сообщение в %s: %s", message.from_user.username if message.from_user else "unknown", message.text)
    await forward_any(message, state)

# пинга (скорость ответа)
@dp.message(Command("ping"))
async def pingcom(message: Message):
    logger.info("Получена команда /ping от @%s", message.from_user.username if message.from_user else "unknown")
    await ping(message)

# проверка бота
@dp.message(Command("echobot"))
async def echobot(message: Message):
    logger.info("Получена команда /echobot от @%s", message.from_user.username if message.from_user else "unknown")
    await botcommand(message)

# кадыров
@dp.message(Command("kadyrov"))
async def kadyrobv(message: Message):
    logger.info("Получена команда /kadyrov от @%s", message.from_user.username if message.from_user else "unknown")
    await kadyrov_command(message)

# пельмени и шлепа
@dp.message(Command("pelmeni"))
async def pelmeni(message: Message):
    logger.info("Получена команда /pelmeni от @%s", message.from_user.username if message.from_user else "unknown")
    await pelmeni_command(message)

# id
@dp.message(Command("id"))
async def id(message: Message):
    logger.info("Получена команда /id от @%s", message.from_user.username if message.from_user else "unknown")
    await id_command(message)

# chat id
@dp.message(Command("chat_id"))
async def chatId(message: Message):
    logger.info("Использование /chat_id от @%s", message.from_user.username if message.from_user else "unknown")
    await chatid(message)

# монетка
@dp.message(Command("echo_coin"))
async def echocoin(message: Message):
    logger.info("Получена команда /echo_coin от @%s", message.from_user.username if message.from_user else "unknown")
    await coin_command(message)

# ! ВЗЛОМ ПЕНТАГОНА >:DDDD
@dp.message(Command("hackpentagon"))
async def hacking(message: Message):
    logger.info("ВЗЛАМЫВАЕМ ПЕНТАГОН С @%s", message.from_user.username if message.from_user else "unknown")
    await hackproc(message)

# сообщения триггеры
@dp.message()
async def trigger(message: Message):
    if message.text is None or message.text.startswith("/"):
        return
    logger.info("Текстовое сообщение от @%s: %s", message.from_user.username if message.from_user else "unknown", message.text)
    await triggers(message)

@dp.message()
async def register(message: Message):
    if message.from_user is None or not message.text or message.text.startswith("/"):
        return

    user_id = str(message.from_user.id)
    logger.info("Регистрация пользователя @%s", user_id)
    if user_id not in punishments:
        punishments[user_id] = {
            "username": message.from_user.username,
            "warns": 0,
            "muted_until": 0,
            "banned": False,
        }

    save()

# манини блядини
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

# run'им бота
if __name__ == "__main__":
    logger.info("Бот запускается...")
    asyncio.run(main())
import asyncio
import random
from aiogram.types import Message
from aiogram.filters import Command

async def botcommand(message: Message):
    a = [
          "у аппарата",
          "жалуйтесь",
          "слушаю",
          "на месте",
          "я тут"
    ]
    await message.answer(random.choice(a))

import random
import asyncio
from aiogram.types import Message
from aiogram.filters import Command

async def coin_command(message: Message):
    await message.answer("ну погнали")
    await message.answer_animation("https://cutt.ly/Ct1GIH9X")
    
    await asyncio.sleep(5)
    result = ["решка", "орел", "она взорвалась (иранская какая то монетка)"]
    await message.answer(random.choice(result))
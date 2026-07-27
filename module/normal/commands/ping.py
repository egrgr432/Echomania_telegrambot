import time
import asyncio
from aiogram.types import Message
from aiogram.filters import Command

async def ping(message: Message):
    latency_start = time.perf_counter()
    await message.answer("ок ща")
    latency_end = time.perf_counter()
    
    vremya = (latency_end - latency_start) * 1000
    await message.answer("окей, вот: {0} мс".format(round(vremya, 1)))
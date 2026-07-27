import asyncio
from aiogram.types import Message
from aiogram.filters import Command

async def id_command(message: Message):
    await message.answer(f"id: {message.from_user.id}")
import asyncio
from aiogram.types import Message

async def chatid(message: Message):
    chat_id = message.chat.id
    await message.answer(f"чат id: {chat_id}")
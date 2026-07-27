import asyncio
from aiogram.types import Message
from aiogram.filters import Command, CommandObject

async def echo_comamnd(message: Message, command: CommandObject):
    if not command.args:
        await message.answer("мне нужен текст после твоего /echo")
        return
    await message.answer(command.args)
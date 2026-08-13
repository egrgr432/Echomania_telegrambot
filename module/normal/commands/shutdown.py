import asyncio
from aiogram import Bot
from aiogram.types import Message, FSInputFile
from божий_путеводитель import пути

async def shutcom(message: Message, bot: Bot):
    newgoodsound = FSInputFile(пути.GOODSOUND)

    userId = str(message.from_user.id)
    if userId == пути.OWNERID:
        await bot.send_audio(newgoodsound)
        text = [
            "CHANGE DA WORLD",
            "MY FINAL MESSAGE",
            "GOODBYE."
        ]
        for stripe in text:
            await message.answer(stripe)
            await asyncio.sleep(2)
    else:
        await message.answer("нет")
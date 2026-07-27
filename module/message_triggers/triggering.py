import asyncio
from pathlib import Path as p
from aiogram.types import Message, FSInputFile

BASE_DIR = p(__file__).resolve().parent


async def triggers(message: Message):
    if message.text is None:
        return

    text = message.text.strip().lower()

    if text == "эхобот, ты эхобот?":
        await message.answer("ну да, {0}".format(message.from_user.full_name))
    elif text == "эхобот, как дела?":
        await message.answer("ЫЫАظطخثغشضصقثغظطخثغشضصققغغظظخخثثشضصظطخثغشضصقثغظطخثغشضصققغغظظخخثثشضص")
        await asyncio.sleep(1)
        await message.answer("ну как видишь, {0}".format(message.from_user.full_name))
    elif text == "эхомания":
        await message.answer("ADOLF HITLER 2153 SIE WERDEN IN DEM KAUFT AUSTOLICH JA JA")
    elif text == "эхобот, скинь мем, который поймут только программисты":
        helloworld_print = BASE_DIR / "resources" / "heloworld-print.png"
        if not helloworld_print.exists():
            await message.answer("мем пропал")
            return

        photo = FSInputFile(helloworld_print)
        await message.answer_photo(photo=photo)
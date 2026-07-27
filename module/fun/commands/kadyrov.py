from pathlib import Path as p
from aiogram.types import Message, FSInputFile

BASE_DIR = p(__file__).resolve().parent.parent


async def kadyrov_command(message: Message):
    kadyrov = BASE_DIR / "resources" / "kadyrov.png"
    if not kadyrov.exists():
        await message.answer("картинка пропала")
        return

    photo = FSInputFile(kadyrov)
    await message.answer_photo(photo=photo)
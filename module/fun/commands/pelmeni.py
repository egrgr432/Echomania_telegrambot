from pathlib import Path as p
from aiogram.types import Message, FSInputFile

BASE_DIR = p(__file__).resolve().parent.parent

async def pelmeni_command(message: Message):
    pelmeshki = BASE_DIR / "resources" / "pelmeni.mp4"
    if not pelmeshki.exists():
        await message.answer("видео пропало")
        return

    video = FSInputFile(pelmeshki)
    await message.answer_video(video=video)
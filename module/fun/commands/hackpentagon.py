import time
import asyncio
from aiogram.types import Message

async def hackproc(message: Message):
    await message.answer("нихуя себе заявочка...")
    await asyncio.sleep(1)
    await message.answer("ну ладно, я попробую.😤")
    await asyncio.sleep(2)
    logs = [
        "Initializing secure communication...",
        "Loading cryptographic libraries...",
        "Verifying digital certificates...",
        "Establishing encrypted connection...",
        "Negotiating TLS session...",
        "Generating temporary session key...",
        "Synchronizing secure channels...",
        "Enumerating remote services...",
        "Checking endpoint integrity...",
        "Integrity check completed.",
        "Scanning storage volumes...",
        "Building metadata cache...",
        "Compressing archive...",
        "Calculating SHA-512 checksum...",
        "Encrypting export package...",
        "Uploading report...",
        "Upload complete.",
        "Cleaning temporary files...",
        "Operation completed successfully.",
    ]

    for log in logs:
        await message.answer(f"{log}")
        await asyncio.sleep(0.8)

    await message.answer(
        "все готово.\n\n"
        "весь архив здесь:\n"
        "https://cutt.ly/cytnptwe",
        disable_web_page_preview=True
    )
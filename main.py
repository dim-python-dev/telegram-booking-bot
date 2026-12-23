import asyncio
import logging
import os

from pathlib import Path

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from handlers.commands import router as commands_router
from handlers.booking import router as booking_router
from handlers.continue_booking import router as continue_router

BASE_DIR = Path(__file__).resolve().parent
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            BASE_DIR / "bot.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is not set")

admin_id_str = os.getenv("ADMIN_ID")

if not admin_id_str:
    raise ValueError("ADMIN_ID is not set")

try:
    ADMIN_ID = int(admin_id_str)
except ValueError:
    raise ValueError("ADMIN_ID must be an integer")

async def main():

    if TOKEN is None:
        return

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(commands_router)
    dp.include_router(booking_router)
    dp.include_router(continue_router)

    await dp.start_polling(
        bot,
        admin_id=ADMIN_ID
    )

if __name__ == "__main__":
    asyncio.run(main())
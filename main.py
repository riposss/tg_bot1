import asyncio
import logging
from aiogram import Bot, Dispatcher

from src.handlers import router


BOT_TOKEN = "9104058298:AAECGhs260piFBZfMJJ2ty1WvC1ffzFRMKM"


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(router)
    await dp.start_polling(bot)     # отправляет запросы на тг-сервер


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())         # для запуска бота

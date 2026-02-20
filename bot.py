import asyncio
from aiogram import Bot, Dispatcher, Router
import logging
from handlers import router
from auth import auth_router
from aiogram.fsm.storage.memory import MemoryStorage
import os

from dotenv import load_dotenv #i used this library to hide my token

load_dotenv()
TOKEN = os.getenv('TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())
dp.include_router(router=router) #connecting 'handlers.py'
dp.include_router(router=auth_router) #connecting 'auth.py'

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__": #this is logging function. I used it to use in terminal, nevermind
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')




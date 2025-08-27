from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart  # Используем только CommandStart
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton
from urllib.parse import quote
from dotenv import load_dotenv
import asyncio
import os
import logging

# Настройка логирования для отладки
logging.basicConfig(level=logging.INFO)

# Загрузка переменных окружения из файла .env
load_dotenv()

# Получение токена бота из переменной окружения
TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise ValueError("Токен бота не найден. Установите переменную окружения TOKEN.")

# Инициализация бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()
dp.include_router(router)

@router.message(CommandStart())  # Обработка команды /start
async def cmd_start(message: types.Message):
    await message.answer("Добро пожаловать! Отправь 'Играть', чтобы начать игру.")

@router.message(lambda message: message.text == "Играть")  # Фильтрация текста "Играть"
async def send_game(message: types.Message):
    user = message.from_user

    # Получение фотографии профиля пользователя (аватар)
    photos = await bot.get_user_profile_photos(user.id, limit=1)
    if photos.total_count > 0:
        file_id = photos.photos[0][0].file_id
        file = await bot.get_file(file_id)
        photo_url = f"https://api.telegram.org/file/bot{TOKEN}/{file.file_path}"
    else:
        photo_url = ""

    # Генерация URL для Web App с данными пользователя
    web_app_url = f"https://pong-game-beryl.vercel.app/?name={quote(user.full_name)}&avatar={quote(photo_url)}"

    # Создание клавиатуры с кнопкой Web App
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Запустить игру", web_app=WebAppInfo(url=web_app_url))]],
        resize_keyboard=True
    )

    await message.answer("Нажми кнопку, чтобы начать играть:", reply_markup=keyboard)

@router.message()  # Обработка всех остальных сообщений
async def handle_all_messages(message: types.Message):
    await message.answer("Отправь 'Играть', чтобы начать игру!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
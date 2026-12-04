from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command

from src.keyboards import reply_buttons, inline_buttons


router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот.",
        reply_markup=reply_buttons
    )
    print(f"команду старт вызвал пользователь {message.from_user.full_name}")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start - приветствие по имени\n"
        f"/help - показать все команды\n"
        
        f"/about — Информация о боте",

        reply_markup=inline_buttons
    )

@router.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "Привет! Я Telegram-бот.\n"
        "Я умею обрабатывать команды и отвечать на сообщения."
    )

@router.message(F.text.lower() == "пока")
async def goodbye(message: Message):
    await message.answer("До свидания! До скорой встречи 👋")



@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    await callback.message.answer("Старт!!!")


@router.message(F.text.lower() == 'группа')
async def cmd_group(message: Message):
    await message.answer("Твоя группа 72-1!")


@router.message(F.text == 'Корзина')
async def cmd_group(message: Message):
    await message.answer("Вот твоя корзина! ЛОВИ")


# Эхо — повторяем любое сообщение (ВСЕГДА последний!)
@router.message()
async def echo(message: Message):
    await message.answer(f'Ты написал: {message.text}')
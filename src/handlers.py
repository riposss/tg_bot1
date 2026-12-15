from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from src.keyboards import restart_keyboard

from src.keyboards import reply_buttons, inline_buttons
from src.keyboards import docs_keyboard
from db.users import create_user
from src.questions import QUSTIONS

router = Router()

class Quiz(StatesGroup):
    waiting_answer = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username
    )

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
        f"/docs — Документация языков программирования\n"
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





@router.message(F.text.lower() == 'группа')
async def cmd_group(message: Message):
    await message.answer("Твоя группа 72-1!")


@router.message(F.text == 'Корзина')
async def cmd_group(message: Message):
    await message.answer("Вот твоя корзина! ЛОВИ")

@router.message(F.text == 'Python')
async def cmd_group(message: Message):
    await message.answer("Python — простой и универсальный язык программирования, используемый для создания ботов, веб-приложений, автоматизации задач, анализа данных и искусственного интеллекта.")

@router.message(F.text == 'Java')
async def cmd_group(message: Message):
    await message.answer("Java — объектно-ориентированный язык программирования, предназначенный для разработки серверных, мобильных и корпоративных приложений.")

@router.message(F.text == 'JavaScript')
async def cmd_group(message: Message):
    await message.answer("JavaScript — язык программирования, используемый для создания интерактивных веб-сайтов, веб-приложений и серверной разработки.")

@router.message(Command("docs"))
async def docs(message: Message):
    await message.answer(
        "Выбери язык, чтобы перейти к официальной документации:",
        reply_markup=docs_keyboard
    )

# FSM
# Старт викторины по инлайн кнопке
@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)
    await callback.message.answer(f"Вопрос 1: {QUSTIONS[0]['q']}")


@router.message(Quiz.waiting_answer)
async def handle_message(message: Message, state: FSMContext):
    if message.text is None:
        await message.answer("Пожалуйста, отправь текстовый ответ!")
        return

    data = await state.get_data()
    index = data["index"]
    score = data["score"]

    if message.text.strip().lower() == QUSTIONS[index]['a']:
        score += 1
        await message.answer("Правильно! +1")
    else:
        await message.answer(
            f"Неверно. Правильный ответ: {QUSTIONS[index]['a']}"
        )

    index += 1

    if index >= len(QUSTIONS):
        await state.clear()

        await message.answer(
            f"🏁 Викторина завершена!\n"
            f"🏆 Твой результат: {score}/{len(QUSTIONS)}\n\n"
            f"Хочешь сыграть снова?",
            reply_markup=restart_keyboard
        )
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {QUSTIONS[index]['q']}")
    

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
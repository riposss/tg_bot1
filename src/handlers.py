from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from src.keyboards import reply_buttons, inline_buttons
from db.users import create_user, get_user
from db.results import get_score, save_result
from db.questions import get_all_questions
from db.stats import get_history, get_hardest_question, get_top_users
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
        f"/about — Информация о боте\n"
        f"/score - твой счет\n"
        f"/history - история ответов\n"
        f"/stats - статистика",
        reply_markup=inline_buttons
    )



@router.message(Command('score'))
async def cmd_score(message: Message):
    user = get_user(telegram_id=message.from_user.id)
    if not user:
        await message.answer("Сначала напиши команду /start")
    data = get_score(user_id=user["id"])
    await message.answer(f"Твой счет: {data["correct"]}/{data["total"]}")

@router.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "Привет! Я Telegram-бот.\n"
        "Я умею обрабатывать команды и отвечать на сообщения."
    )

@router.message(F.text.lower() == "пока")
async def goodbye(message: Message):
    await message.answer("До свидания! До скорой встречи 👋")

@router.message(Command('history'))
async def cmd_history(message: Message):
    history = get_history(telegram_id=message.from_user.id)
    if not history:
        await message.answer("В БД ответов нету!")

    text = 'Последние ответы:\n\n'
    for i, row in enumerate(history, 1):
        mark = 'Верно' if row['is_correct'] else 'Неверно'
        text += f"{i}. {mark} - {row['question_text']}\n"

    await message.answer(text)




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

@router.message(Command('stats'))
async def cmd_stats(message: Message):
    question = get_hardest_question()
    users = get_top_users()

    if not question:
        await message.answer("В БД пока нет ответов!")
        return

    text = "Статистика:\n\n"

    text += f"Самый сложный вопрос: {question['question_text']}\n"
    text += f"Правильных ответов: {question['correct']}\n\n"

    text += "Топ пользователей:\n"

    for i, user in enumerate(users, 1):
        text += f"{i}. {user['username']} - {user['correct']}\n"

    await message.answer(text)

# FSM
# Старт викторины по инлайн кнопке
@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    questions = get_all_questions()     # тянем из БД
    
    if not questions:
        await callback.message.answer("Вопросов нет в БД")
        return
    
    await state.update_data(index=0, score=0, questions=questions)   # сохраняю прогресс
    await state.set_state(Quiz.waiting_answer)  # присвоение состояние
    await callback.message.answer(f"Вопрос 1: {questions[0]["question_text"]}")


@router.message(Quiz.waiting_answer)
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]
    questions = data["questions"]
    user = get_user(telegram_id=message.from_user.id)
    q = questions[index]

    is_correct = message.text.lower() == q["correct_answer"]
    save_result(
        user_id=user["id"],
        question_id=q['id'],
        is_correct=is_correct
        )

    if is_correct:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(f"Неверно. Правильный ответ: {q["correct_answer"]}")

    index += 1
    if index >= len(questions):
        await message.answer(f"Конец! Счет: {score}/{len(questions)}")
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {questions[index]["question_text"]}")

    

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
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup


reply_buttons = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Корзина"), KeyboardButton(text="Контакты")],
    [KeyboardButton(text="Каталог"),KeyboardButton(text="Python")],
    [KeyboardButton(text="Java"), KeyboardButton(text="JavaScript")]


], resize_keyboard=True, input_field_placeholder="Выбери кнопку")


inline_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")],
    [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")]
])

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

docs_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Документация Python", url="https://docs.python.org/3/")],
    [InlineKeyboardButton(text="Документация JS", url="https://developer.mozilla.org/ru/docs/Web/JavaScript")],
    [InlineKeyboardButton(text="Документация Java", url="https://dev.java/learn/")]
])

restart_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🔄 Сыграть снова", callback_data="start_quiz")]
])
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


start_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Начать диалог с AI', callback_data='start_message1')],
    [InlineKeyboardButton(text='Начать диалог с AI с собственной базой знаний', callback_data='start_message2')],
    [InlineKeyboardButton(text='Ваш Профиль', callback_data='start_message3')],
    [InlineKeyboardButton(text='Написать отзыв или заказать AI для бизнеса', callback_data='start_message4')],
    [InlineKeyboardButton(text='Техническая поддержка', callback_data='start_message5')]])

# инлайн кнопки в асинхронной функции для раздела ИИ без контекста

async def llm_noragsystem():
    llms_choice = InlineKeyboardBuilder()
    llms_choice.add(InlineKeyboardButton(text='Mistral ai', callback_data = 'mistralai'),
                    InlineKeyboardButton(text='qwen ai', callback_data = 'qwenai'),
                    InlineKeyboardButton(text='gpt-oss ai', callback_data = 'gptossai'),
                    InlineKeyboardButton(text='gemma3 ai', callback_data = 'gemma3ai'),
                    InlineKeyboardButton(text='Вернуться в меню', callback_data = 'back'))
    return llms_choice.adjust(1).as_markup()


# инлайн кнопки в асинхронной функции для раздела ИИ с контекстом на базе ресёрч движка

async def llm_ragsystem():
    llms_choice = InlineKeyboardBuilder()
    llms_choice.add(InlineKeyboardButton(text='Mistral ai', callback_data = 'mistralai'),
                    InlineKeyboardButton(text='qwen ai', callback_data = 'qwenai'),
                    InlineKeyboardButton(text='gpt-oss ai', callback_data = 'gptossai'),
                    InlineKeyboardButton(text='gemma3 ai', callback_data = 'gemma3ai'),
                    InlineKeyboardButton(text='Вернуться в меню', callback_data = 'back'))
    return llms_choice.adjust(1).as_markup()


async def profilusers_button():
    prof = InlineKeyboardBuilder()
    prof.add(InlineKeyboardButton(text='Купить премиум', callback_data = 'mistralai'),
             InlineKeyboardButton(text='Вернуться в меню', callback_data = 'back'))
    return prof.adjust(1).as_markup()

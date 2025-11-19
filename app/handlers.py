from aiogram import F, Router, Bot, types
from aiogram.types import Message, CallbackQuery, PreCheckoutQuery, LabeledPrice
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

import app.keyboards as kb


router = Router()

class message_memory(StatesGroup):
    starts = State()

@router.message(CommandStart())
async def dd(message: Message, state: FSMContext):
    await message.answer('Приветствуем, это AI ассистент, работающий на основе вашей базы знаний \n\nБолее подробно про ассистента можно ознакомиться по ссылке <a href="https://github.com">DrawAI</a>', parse_mode='HTML', reply_markup=kb.start_menu)
    # await state.set_state(message_memory.starts)


@router.callback_query(F.data == 'start_message1')
async def ai_noragsystem(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text('<b>Выберите LLM модель</b> <i>без поддержки бз(контекста)</i>', parse_mode = 'HTML', reply_markup = await kb.llm_noragsystem())

@router.callback_query(F.data == 'start_message2')
async def ai_ragsystem(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text('Вы выбрали AI с использованием контекста ',reply_markup=await kb.llm_ragsystem())


@router.callback_query(F.data == 'back')
async def backs(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text('Приветствуем, это AI ассистент, работающий на основе вашей базы знаний \n\nБолее подробно про ассистента можно ознакомиться по ссылке <a href="https://github.com">DrawAI</a>', parse_mode='HTML', reply_markup=kb.start_menu)

@router.callback_query(F.data == 'start_message3')
async def profil_user(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer('Ваш баланс и ', reply_markup= await kb.profilusers_button())

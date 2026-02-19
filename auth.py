from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import keyboard as kb

auth_router = Router(name='auth_router')

PASSWORD = "30082025"
AUTHORIZED_USERS: set[int] = set()

class Auth(StatesGroup):
    waiting_password = State()

@auth_router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    user_id = message.from_user.id

    if user_id in AUTHORIZED_USERS:
        await message.answer("✅ Уже авторизован(а). Открываю меню…", reply_markup=kb.menu_kb())
        return

    await message.answer("Привет, Маргоша! Это твоя валентинка, и прежде чем с ней ознакомиться, Введи пароль: ")
    await state.set_state(Auth.waiting_password)

@auth_router.message(Auth.waiting_password)
async def check_password(message: Message, state: FSMContext):
    if message.text == PASSWORD:
        AUTHORIZED_USERS.add(message.from_user.id)
        await state.clear()
        await message.answer("💖 Верно! Доступ открыт. Чтобы разобраться в опциях, нажми на кнопку Помощь с ботом 🫶",reply_markup=kb.menu_kb())
    else:
        await message.answer("❌ Неверно. Попробуй ещё раз:")




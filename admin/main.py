from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from buttons.inline_buttons.inline import admin_menyu
from buttons.inline_buttons.admin_buttoons import admin_menyu
from config_data.config import admins
from aiogram.fsm.context import FSMContext
from state.reklama import Reklama
from db.db_main import AdsUsers

admin_router = Router()
@admin_router.message(CommandStart(), F.from_user.id.in_(admins))
async def StartBot(message: Message):
    await message.answer(
        "Assalomu alaykum! Sizni kutyabmiz.",
        reply_markup=admin_menyu
    )
@admin_router.callback_query(F.data == 'reklama', F.from_user.id.in_(admins))
async def ReklamaBot(call: CallbackQuery, state: FSMContext):
    await call.message.answer("📢 Reklamangizni yuboring:")
    await state.set_state(Reklama.reklama)

@admin_router.message(Reklama.reklama)
async def ReklamaYuborish(message: Message, state: FSMContext):
    """
    FSM orqali olingan reklamani barcha foydalanuvchilarga yuboradi
    """
    users = AdsUsers()  
    for user_id in users:
        await message.copy_to(chat_id=user_id[0])

    await message.answer("✅ Reklama yuborildi!")
    await state.clear()
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from buttons.inline_buttons.admin_buttoons import admin_menyu
from config_data.config import admins
from db.db_main import AdsUsers, add_category
from config_data.clasa_data import Reklama
from state.kategory import CategoryState
from buttons.inline_buttons.inline import tasdiq

admin_router = Router()

@admin_router.message(CommandStart(), F.from_user.id.in_(admins))
async def StartBot(message: Message):
    await message.answer("Assalomu alaykum! Sizni kutyabmiz.",reply_markup=admin_menyu)



@admin_router.callback_query(F.data == 'reklama', F.from_user.id.in_(admins))
async def ReklamaBot(call: CallbackQuery, state: FSMContext):
    await call.message.answer("📢 Reklamangizni yuboring:")
    await state.set_state(Reklama.reklama)



@admin_router.message(Reklama.reklama)
async def ReklamaYuborish(message: Message, state: FSMContext):
    users = AdsUsers()  
    for user_id in users:
        await message.copy_to(chat_id=user_id[0])
    await message.answer("✅ Reklama yuborildi!")
    await state.clear()

@admin_router.callback_query(F.data == 'kategoriya', F.from_user.id.in_(admins))
async def add_category_start(call: CallbackQuery, state: FSMContext):
    await call.message.answer("📝 Kategoriya nomini kiriting:")
    await state.set_state(CategoryState.name)

@admin_router.message(CategoryState.name, F.from_user.id.in_(admins))
async def add_category_name(message: Message, state: FSMContext):
    nomi = message.text
    await state.update_data(name=nomi)
    await message.answer(f"Siz '{nomi}' kategoriyasini qo'shmoqchimisiz?", reply_markup=tasdiq)
    await state.set_state(CategoryState.check)

@admin_router.callback_query(CategoryState.check, F.from_user.id.in_(admins))
async def add_category_check(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    nomi = data.get('name')
    if call.data == "tasdiqlash":
        add_category(nomi)
        await call.message.answer(f"✅ '{nomi}' kategoriyasi muvaffaqiyatli qo'shildi!", reply_markup=admin_menyu)
        await state.clear()
    elif call.data == "bekor":
        await call.message.answer("❌ Kategoriya qo'shish bekor qilindi.", reply_markup=admin_menyu)
        await state.clear()
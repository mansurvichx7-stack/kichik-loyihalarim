from aiogram import Router, F, Bot
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from buttons.inline_buttons.inline import menu1, kanal_btn
from config_data.clasa_data import saqlsh
from config_data.config import kanal_id, kanal1
from db.db_main import add_user, get_user

router1 = Router()


@router1.message(CommandStart())
async def start_cmd(message: Message, state: FSMContext, bot: Bot):
    await state.clear()
    user_id = message.from_user.id
    username = message.from_user.username
    ism = message.from_user.first_name

    existing_user = get_user(user_id)

    if existing_user:
        user1 = await bot.get_chat_member(kanal_id, user_id)
        user2 = await bot.get_chat_member(kanal1, user_id)

        if user1.status in ["member", "administrator", "creator"] and \
           user2.status in ["member", "administrator", "creator"]:
            await message.answer(
                f"👋 Xush kelibsiz, {existing_user[4] or ism}!\n🧭 Quyidagi tugmalardan birini tanlang 👇",
                reply_markup=menu1
            )
        else:
            await message.answer("❌ Avval kanallarga obuna bo'ling", reply_markup=kanal_btn)
    else:
        add_user(user_id, username, ism, telefon=None)
        await state.set_state(saqlsh.waiting_for_name)
        await message.answer("Assalomu alekum 👋 Iltimos, ismingizni kiriting 👇")


@router1.callback_query(F.data == "tek")
async def check_sub(callback: CallbackQuery, bot: Bot):
    user_id = callback.from_user.id
    user1 = await bot.get_chat_member(kanal_id, user_id)
    user2 = await bot.get_chat_member(kanal1, user_id)

    if user1.status in ["member", "administrator", "creator"] and \
       user2.status in ["member", "administrator", "creator"]:
        await callback.message.answer(
            "✅ Siz kanallarga obuna bo'lgansiz",
            reply_markup=menu1
        )
    else:
        await callback.answer("❌ Avval kanallarga obuna bo'ling", show_alert=True)


@router1.message(saqlsh.waiting_for_name)
async def get_name(message: Message, state: FSMContext, bot: Bot):
    name = message.text
    await state.clear()
    user_id = message.from_user.id
    user1 = await bot.get_chat_member(kanal_id, user_id)
    user2 = await bot.get_chat_member(kanal1, user_id)

    if user1.status in ["member", "administrator", "creator"] and \
       user2.status in ["member", "administrator", "creator"]:
        await message.answer(
            f"😊 Tanishganimdan xursandman, {name}!\n🧭 Quyidagi tugmalardan birini tanlang 👇",
            reply_markup=menu1
        )
    else:
        await message.answer("❌ Avval kanallarga obuna bo'ling", reply_markup=kanal_btn)
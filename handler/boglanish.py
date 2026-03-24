from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from config_data.clasa_data import saqlsh
from buttons.inline_buttons.inline import menu1
from buttons.reply_buttons.reply import contact
from db.db_main import add_user

admin = '6611222144'
contact1 = Router()


@contact1.callback_query(F.data == "boglanish")
async def boglanish(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("✍️ Iltimos, ism-familiyangizni yozing:")
    await state.set_state(saqlsh.ism)


@contact1.message(saqlsh.ism)
async def ism_handler(message: Message, state: FSMContext):
    await state.update_data(ism=message.text)
    await message.answer(
        "📞 Endi telefon raqamingizni yuboring:",
        reply_markup=contact
    )
    await state.set_state(saqlsh.tel)


@contact1.message(saqlsh.tel)
async def get_phone(message: Message, state: FSMContext):
    if message.contact:
        telefon = message.contact.phone_number
    elif message.text:
        telefon = message.text
    else:
        await message.answer("❌ Iltimos, telefon raqamingizni yuboring yoki tugmani bosing.")
        return

    await state.update_data(telefon=telefon)
    await message.answer("📝 Endi arizangizni yozib yuboring:")
    await state.set_state(saqlsh.ariza)


@contact1.message(saqlsh.ariza)
async def get_ariza(message: Message, state: FSMContext):
    data = await state.get_data()
    ism1 = data.get("ism")
    telefon1 = data.get("telefon")
    ariza = message.text
    user_id = message.from_user.id
    username = message.from_user.username
    add_user(user_id=user_id, username=username, ism=ism1, telefon=telefon1)

    await message.bot.send_message(
        chat_id=admin,
        text=f"📬 Yangi ariza:\n👤 Ism: {ism1}\n📞 Telefon: {telefon1}\n📝 Ariza: {ariza}"
    )
    await message.answer(
        "✅ Arizangiz qabul qilindi! Tez orada siz bilan bog'lanamiz.",
        reply_markup=menu1
    )
    await state.clear()







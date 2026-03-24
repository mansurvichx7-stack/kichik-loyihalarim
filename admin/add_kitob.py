from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from config_data.config import admins
from state.kitoblar import ProductState
from aiogram.fsm.context import FSMContext
from db.db_main import add_book, get_categories
from buttons.inline_buttons.admin_buttoons import CategoryButtons, admin_menyu
from buttons.inline_buttons.inline import tasdiq

addrouter = Router()


@addrouter.callback_query(F.data == "kitob", F.from_user.id.in_(admins))
async def ProductBot(call: CallbackQuery, state: FSMContext):
    await call.message.answer(
        "📂 Kitobni kategoriyasini tanlang:",
        reply_markup=CategoryButtons(categors=get_categories())
    )
    await state.set_state(ProductState.category)


@addrouter.callback_query(ProductState.category, F.from_user.id.in_(admins))
async def ProductCategory(call: CallbackQuery, state: FSMContext):
    xabar = call.data
    if xabar.startswith("cat_"):
        cat_id = int(xabar.split("_")[1])
        for i in get_categories():
            if cat_id == i[0]:
                await state.update_data(id=cat_id, cate=i[1])
                await call.message.answer("✏️ Kitob nomini yuboring:")
                await state.set_state(ProductState.name)
                return
    await call.answer("❌ Buttonlardan tanlang!", show_alert=True)


@addrouter.message(ProductState.name, F.from_user.id.in_(admins))
async def ProductName(message: Message, state: FSMContext):
    xabar = message.text
    await state.update_data(nomi=xabar)
    await message.answer("📝 Tavsifini yuboring:")
    await state.set_state(ProductState.tavsif)


@addrouter.message(ProductState.tavsif, F.from_user.id.in_(admins))
async def ProductDescription(message: Message, state: FSMContext):
    xabar = message.text
    await state.update_data(tavsif=xabar)
    await message.answer("💰 Narxini yuboring:")
    await state.set_state(ProductState.price)


@addrouter.message(ProductState.price, F.from_user.id.in_(admins))
async def ProductPrice(message: Message, state: FSMContext):
    xabar = message.text

    if not xabar.isdigit():
        await message.answer("❌ Narx faqat son bo‘lishi kerak!")
        return

    await state.update_data(price=xabar)
    await message.answer("🖼 Rasm yuboring:")
    await state.set_state(ProductState.image)


@addrouter.message(ProductState.image, F.from_user.id.in_(admins))
async def ProductImage(message: Message, state: FSMContext):
    if not message.photo:
        await message.answer("❌ Iltimos, rasm yuboring!")
        return

    xabar = message.photo[-1].file_id
    await state.update_data(image=xabar)

    data = await state.get_data()
    category = data.get("cate")
    name = data.get("nomi")
    tavsif = data.get("tavsif")
    pul = data.get("price")

    await message.answer_photo(
        photo=xabar,
        caption=(
            f"📂 Kategoriya: {category}\n"
            f"📝 Nomi: {name}\n"
            f"📄 Tavsif: {tavsif}\n"
            f"💰 Narx: {pul}"
        ),
        reply_markup=tasdiq
    )
    await state.set_state(ProductState.check)


@addrouter.callback_query(ProductState.check, F.from_user.id.in_(admins))
async def ProductConfirm(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    id = data.get("id")
    name = data.get("nomi")
    tavsif = data.get("tavsif")
    pul = data.get("price")
    image = data.get("image")

    if call.data == "tasdiqlash":
        add_book(
            nomi=name,
            tavsif=tavsif,
            narx=int(pul),
            rasm=image,
            kategoriya_id=int(id)
        )
        await call.message.answer("✅ Kitob muvaffaqiyatli qo‘shildi!")
        await state.clear()

    elif call.data == "bekor":
        await call.message.answer(
            "❌ Kitob qo‘shish bekor qilindi.",
            reply_markup=admin_menyu
        )
        await state.clear()
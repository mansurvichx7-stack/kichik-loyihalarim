from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from db.db_main import get_categories, get_books, add_to_cart, get_cart, remove_from_cart, clear_cart, get_cart_total

kitob1 = Router()


@kitob1.callback_query(F.data == "kitoblar")
async def kitoblar_start(callback: CallbackQuery):
    categories = get_categories()

    if not categories:
        await callback.message.answer("📂 Hozircha kategoriyalar yo'q.")
        return

    builder = InlineKeyboardBuilder()
    for cat in categories:
        builder.add(
            InlineKeyboardButton(
                text=cat[1],
                callback_data=f"usercat_{cat[0]}"
            )
        )
    builder.adjust(1)

    await callback.message.answer(
        "📂 Kategoriyani tanlang:",
        reply_markup=builder.as_markup()
    )


@kitob1.callback_query(F.data.startswith("usercat_"))
async def show_books(callback: CallbackQuery):
    cat_id = int(callback.data.split("_")[1])
    books = get_books(cat_id)

    if not books:
        builder = InlineKeyboardBuilder()
        builder.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="kitoblar"))
        builder.adjust(1)

        await callback.message.answer(
            "📚 Bu kategoriyada kitoblar yo'q.",
            reply_markup=builder.as_markup()
        )
        return

    for book in books:
        book_id = book[0]
        nomi = book[1]
        tavsif = book[2]
        narx = book[3]
        rasm = book[4]

        caption = (
            f"📖 {nomi}\n"
            f"📝 {tavsif}\n"
            f"💰 Narx: {narx} so'm"
        )

        builder = InlineKeyboardBuilder()
        builder.add(
            InlineKeyboardButton(
                text="🛒 Savatga qo‘shish",
                callback_data=f"addcart_{book_id}"
            )
        )
        builder.add(
            InlineKeyboardButton(
                text="🛍 Savat",
                callback_data="view_cart"
            )
        )
        builder.add(
            InlineKeyboardButton(
                text="🔙 Orqaga",
                callback_data="kitoblar"
            )
        )
        builder.adjust(1)

        if rasm:
            try:
                await callback.message.answer_photo(
                    photo=rasm,
                    caption=caption,
                    reply_markup=builder.as_markup()
                )
            except:
                await callback.message.answer(
                    caption,
                    reply_markup=builder.as_markup()
                )
        else:
            await callback.message.answer(
                caption,
                reply_markup=builder.as_markup()
            )


@kitob1.callback_query(F.data.startswith("addcart_"))
async def add_cart_handler(callback: CallbackQuery):
    book_id = int(callback.data.split("_")[1])
    tg_id = callback.from_user.id

    add_to_cart(tg_id, book_id)
    await callback.answer("✅ Savatga qo‘shildi", show_alert=True)


@kitob1.callback_query(F.data == "view_cart")
async def view_cart_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    cart_items = get_cart(tg_id)

    if not cart_items:
        builder = InlineKeyboardBuilder()
        builder.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="kitoblar"))
        builder.adjust(1)

        await callback.message.answer(
            "🛒 Savatingiz bo‘sh.",
            reply_markup=builder.as_markup()
        )
        return

    text = "🛍 Savatingiz:\n\n"
    builder = InlineKeyboardBuilder()

    for item in cart_items:
        cart_id = item[0]
        nomi = item[1]
        narx = item[2]
        soni = item[3]
        jami = narx * soni

        text += (
            f"📖 {nomi}\n"
            f"💰 {narx} x {soni} = {jami} so'm\n\n"
        )

        builder.add(
            InlineKeyboardButton(
                text=f"❌ {nomi} ni o‘chirish",
                callback_data=f"delcart_{cart_id}"
            )
        )

    total = get_cart_total(tg_id)
    text += f"🧾 Jami: {total} so'm"

    builder.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="kitoblar"))
    builder.adjust(1)

    await callback.message.answer(
        text,
        reply_markup=builder.as_markup()
    )


@kitob1.callback_query(F.data.startswith("delcart_"))
async def delete_cart_item(callback: CallbackQuery):
    cart_id = int(callback.data.split("_")[1])
    remove_from_cart(cart_id)

    await callback.answer("❌ Savatdan o‘chirildi", show_alert=True)



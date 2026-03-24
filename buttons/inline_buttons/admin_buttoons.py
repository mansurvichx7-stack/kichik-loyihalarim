from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

admin_menyu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📂 Kategoriya qo'shish", callback_data="kategoriya")
        ],
        [
            InlineKeyboardButton(text="📚 Kitob qo'shish", callback_data="kitob")
        ],
        [
            InlineKeyboardButton(text="📋 Kitoblarni ko'rish", callback_data="view_books")
        ],
        [
            InlineKeyboardButton(text="📢 Reklama yuborish", callback_data="reklama")
        ]
    ]
)


from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def CategoryButtons(categors):
    buttons = InlineKeyboardBuilder()

    for cat in categors:
        buttons.add(
            InlineKeyboardButton(
                text=f"{cat[1]}",
                callback_data=f"cat_{cat[0]}"
            )
        )

    buttons.add(InlineKeyboardButton(text="🔙 Ortga", callback_data="ortga"))

    buttons.adjust(1)

    return buttons.as_markup()
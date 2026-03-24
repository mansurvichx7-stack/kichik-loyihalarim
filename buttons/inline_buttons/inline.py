from aiogram.types import (InlineKeyboardMarkup,InlineKeyboardButton,ReplyKeyboardMarkup,KeyboardButton,WebAppInfo)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from db.db_main import get_categories


menu1 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📚 Kitoblar",
                callback_data="kitoblar"
            ),
        ],
        [
            InlineKeyboardButton(
                text="📚 Wiki qidiruv",
                callback_data="wiki"
            ),
            InlineKeyboardButton(
                text="🌍 Tarjima",
                callback_data="tarjimon"
            ),
        ],
        [
            InlineKeyboardButton(
                text="🤖 AI bilan suhbat",
                callback_data="ai_chat"
            ),
        ],
        [
            InlineKeyboardButton(
                text="ℹ️ Men haqimda",
                web_app=WebAppInfo(
                    url="https://sadullaevmansurbek58-ctrl.github.io/murod-portfolio/"
                )
            ),
        ],
        [
            InlineKeyboardButton(
                text="📞 Bog‘lanish",
                callback_data="boglanish"
            ),
        ],
    ]
)


orqaga = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🔙 Ortga",
                callback_data="orqaga"
            )
        ]
    ]
)

tasdiq = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Tasdiqlash ✅",
                callback_data="tasdiqlash"
            ),
            InlineKeyboardButton(
                text="Bekor qilish 🚫",
                callback_data="bekor"
            )
        ]
    ]
)

kanal_btn = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📢 Kanal 1", url="https://t.me/testuchun_n2")],
        [InlineKeyboardButton(text="📢 Kanal 2", url="https://t.me/test_N3")],
        [InlineKeyboardButton(text="✅ Tekshirish", callback_data="tek")]
    ]
)

def get_category_keyboard():
    builder = InlineKeyboardBuilder()
    categories = get_categories()
    for cat in categories:
        builder.add(InlineKeyboardButton(text=cat[1], callback_data=f"cat_{cat[0]}"))
    builder.adjust(2)
    return builder.as_markup()
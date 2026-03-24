from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from groq import Groq
from dotenv import load_dotenv
from buttons.inline_buttons.inline import orqaga
import os

load_dotenv()

router4 = Router()
client = Groq(api_key=(""))


# 👉 AI tugma bosilganda
@router4.callback_query(F.data == "ai_chat")
async def ai_start(call: CallbackQuery, state: FSMContext):
    await call.message.answer("🤖 AI bilan suhbat boshlandi.\nSavolingni yoz 👇")
    await state.set_state("ai_chat")


# 👉 user yozsa AI javob beradi
@router4.message()
async def ai_chat_handler(message: Message, state: FSMContext):
    if await state.get_state() != "ai_chat":
        return

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Sen foydali yordamchisan."},
                {"role": "user", "content": message.text}
            ]
        )

        javob = response.choices[0].message.content
        await message.answer(javob, reply_markup=orqaga)

    except Exception as e:
        await message.answer(f"Xatolik: {e}")
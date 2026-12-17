import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv


load_dotenv(override=True)
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

dp = Dispatcher()

# Услуги: бирка -> (название, цена)
SERVICES = {
    "men": ("Мужская стрижка", "5 000 ₸"),
    "beard": ("Стрижка + борода", "7 000 ₸"),
    "kids": ("Детская стрижка", "4 000 ₸"),
}
TIMES = ["11:00", "12:30", "14:00", "15:30", "17:00", "18:30"]



class Booking(StatesGroup):
    service = State()
    time = State()
    name = State()


def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✂️ Записаться", callback_data="book")],
        [
            InlineKeyboardButton(text="💈 Услуги и цены", callback_data="services"),
            InlineKeyboardButton(text="📍 Адрес", callback_data="address"),
        ],
    ])


def services_kb():
    
    rows = []
    for key, (title, price) in SERVICES.items():
        rows.append([InlineKeyboardButton(text=f"{title} — {price}", callback_data=f"service:{key}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def times_kb():
    
    rows = []
    for i in range(0, len(TIMES), 3):
        row = [InlineKeyboardButton(text=t, callback_data=f"time:{t}") for t in TIMES[i:i + 3]]
        rows.append(row)
    return InlineKeyboardMarkup(inline_keyboard=rows)


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    
    await state.clear()
    name = message.from_user.first_name
    await message.answer(
        f"Привет, {name}! 👋\n"
        "Я бот-администратор барбершопа. Помогу записаться без звонков.\n\n"
        "Выберите, что вас интересует:",
        reply_markup=main_menu(),
    )


@dp.callback_query(F.data == "services")
async def services(callback: CallbackQuery):
    lines = [f"• {title} — {price}" for title, price in SERVICES.values()]
    await callback.message.answer("💈 Услуги и цены:\n\n" + "\n".join(lines))
    await callback.answer()


@dp.callback_query(F.data == "address")
async def address(callback: CallbackQuery):
    await callback.message.answer(
        "📍 Караганда, ул. Примерная, 10\n"
        "🕐 Работаем каждый день с 10:00 до 21:00"
    )
    await callback.answer()


# --- ЗАПИСЬ ---

@dp.callback_query(F.data == "book")
async def book(callback: CallbackQuery, state: FSMContext):
    await state.set_state(Booking.service)
    await callback.message.answer("Выберите услугу:", reply_markup=services_kb())
    await callback.answer()


@dp.callback_query(Booking.service, F.data.startswith("service:"))
async def choose_service(callback: CallbackQuery, state: FSMContext):
    key = callback.data.split(":")[1]         
    if key not in SERVICES:                    
        await callback.answer("Нет такой услуги", show_alert=True)
        return
    await state.update_data(service=key)
    await state.set_state(Booking.time)
    title = SERVICES[key][0]
    await callback.message.answer(
        f"✂️ {title}\n\nСвободное время на завтра:",
        reply_markup=times_kb(),
    )
    await callback.answer()


@dp.callback_query(Booking.time, F.data.startswith("time:"))
async def choose_time(callback: CallbackQuery, state: FSMContext):
    
    time = callback.data.split(":", 1)[1]
    if time not in TIMES:
        await callback.answer("Нет такого времени", show_alert=True)
        return
    await state.update_data(time=time)
    await state.set_state(Booking.name)
    await callback.message.answer("Как к вам обращаться? Напишите имя 👇")
    await callback.answer()


@dp.message(Booking.name, F.text)
async def enter_name(message: Message, state: FSMContext):
    name = message.text.strip()
    
    if not name or len(name) > 40:
        await message.answer("Напишите имя покороче, до 40 символов 🙂")
        return

    data = await state.get_data()
    title, price = SERVICES[data["service"]]
    time = data["time"]

    await message.answer(
        "✅ Вы записаны!\n\n"
        f"✂️ {title} ({price})\n"
        f"📅 Завтра в {time}\n"
        f"👤 {name}\n\n"
        "Ждём вас! Если планы изменятся — напишите нам."
    )

   
    user = message.from_user
    contact = f"@{user.username}" if user.username else f"id {user.id}"
    await message.bot.send_message(
        ADMIN_ID,
        "🔔 Новая запись\n\n"
        f"👤 {name} ({contact})\n"
        f"✂️ {title}\n"
        f"📅 Завтра в {time}",
    )

    await state.clear()


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
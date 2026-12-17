 Barber Booking Bot

Telegram bot that books clients for a barbershop 24/7 and sends every new booking to the owner.

[English](#english) | [Русский](#русский)

 English

 Features
- Main menu with inline buttons: booking, services & prices, address
- Step-by-step booking: service → time → client name
- Instant booking notification to the owner in Telegram
- Input validation: fake button data and too long names are rejected
- Bot token and owner ID are stored in `.env`, never in the code

 Tech
Python, aiogram 3 (FSM), python-dotenv

 Setup
1. Create a bot with @BotFather and copy the token.
2. Get your Telegram ID from @userinfobot.
3. Install:
       git clone https://github.com/Dragont4568/barber-booking-bot.git
       cd barber-booking-bot
       python3 -m venv venv
       source venv/bin/activate
       pip install -r requirements.txt

4. Create a .env file:

       BOT_TOKEN=your_bot_token
       ADMIN_ID=your_telegram_id

5. Run: python bot.py

 Русский

Telegram-бот, который круглосуточно записывает клиентов в барбершоп и отправляет каждую запись владельцу.

 Возможности
- Главное меню с кнопками: запись, услуги и цены, адрес
- Пошаговая запись: услуга → время → имя клиента
- Мгновенное уведомление владельцу в Telegram
- Проверка ввода: поддельные данные кнопок и слишком длинные имена отклоняются
- Токен бота и ID владельца хранятся в .env, а не в коде

 Запуск
Шаги те же, что в разделе English выше.

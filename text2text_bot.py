import telebot
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Получаем ключи из переменных окружения
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Проверяем, что ключи были загружены
if not TELEGRAM_BOT_TOKEN or not GEMINI_API_KEY:
    print("Ошибка: Токены не найдены. Убедитесь, что .env файл настроен правильно.")
    exit()

# Настройка Gemini API с использованием ключа из .env
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash-latest')

# Инициализация бота
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)


# Обработчик текстовых сообщений
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # Отправляем сообщение пользователя в модель Gemini
        response = model.generate_content(message.text)

        # Получаем ответ от ИИ
        ai_response = response.text

        # Отправляем ответ пользователю в Telegram
        bot.reply_to(message, ai_response)

    except Exception as e:
        bot.reply_to(message, f"Произошла ошибка: {e}")


# Запуск бота
print("Бот запущен и готов принимать сообщения...")
bot.polling()
from bot_instance import bot
from handlers import register_all_handlers

register_all_handlers(bot)

if __name__ == '__main__':
    bot.infinity_polling()
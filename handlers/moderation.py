from utils.permissions import is_admin
from utils.helpers import get_replied_user

def register(bot):

    @bot.message_handler(commands=['ban'])
    def handle_ban(message):
        pass

    @bot.message_handler(commands=['mute'])
    def handle_mute(message):
        pass

    @bot.message_handler(commands=['warn'])
    def handle_warn(message):
        pass
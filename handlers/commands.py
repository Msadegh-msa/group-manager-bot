def register(bot):

    @bot.message_handler(commands=['start'])
    def handle_start(message):
        pass

    @bot.message_handler(commands=['help'])
    def handle_help(message):
        pass

    @bot.message_handler(commands=['rules'])
    def handle_rules(message):
        pass
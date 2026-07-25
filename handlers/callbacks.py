def register(bot):

    @bot.callback_query_handler(func=lambda call: True)
    def handle_callback(call):
        pass
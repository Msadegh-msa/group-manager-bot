def register(bot):

    @bot.message_handler(content_types=['new_chat_members'])
    def handle_new_member(message):
        pass

    @bot.message_handler(content_types=['left_chat_member'])
    def handle_left_member(message):
        pass
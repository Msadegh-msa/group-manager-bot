from handlers import callbacks, commands, moderation, welcome


def register_all_handlers(bot):
    commands.register(bot)
    moderation.register(bot)
    welcome.register(bot)
    callbacks.register(bot)
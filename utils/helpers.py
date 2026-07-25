def get_replied_user(message):
    """اگه پیام ریپلای شده باشه، شیء user اونو برمی‌گردونه، وگرنه None."""
    if message.reply_to_message:
        return message.reply_to_message.from_user
    return None
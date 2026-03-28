def get_response(message: str) -> str:
    if "hello" in message.lower():
        return "Hi!"
    return "I don't understand yet."
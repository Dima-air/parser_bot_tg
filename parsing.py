from pyrogram import Client
import os
from dotenv import load_dotenv

load_dotenv()

api_id = os.getenv('api_id')
api_hash = os.getenv('api_hash')

app = Client("my_session", api_id=api_id, api_hash=api_hash)


# Получаем историю чата
def main():
    with app:
        group_url = "python_parsing"
        messages = app.get_chat_history(group_url, limit=1)
        for message in messages:
            print(message)


main()
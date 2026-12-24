import os
import requests
import time

TOKEN = os.getenv('TELEGRAM_TOKEN')
BASE_URL = f"https://api.telegram.org/bot{TOKEN}/"

def get_updates(offset=None):
    url = BASE_URL + "getUpdates"
    params = {'offset': offset, 'timeout': 100}
    response = requests.get(url, params=params)
    return response.json()

def send_message(chat_id, text):
    url = BASE_URL + "sendMessage"
    params = {'chat_id': chat_id, 'text': text}
    requests.post(url, params=params)

def main():
    print("JARVIS Telegram Bot is online, Sir.")
    offset = None
    while True:
        updates = get_updates(offset)
        if 'result' in updates and updates['result']:
            for update in updates['result']:
                offset = update['update_id'] + 1
                chat_id = update['message']['chat']['id']
                text = update['message'].get('text', '')
                
                # Logic: Respond to commands
                if text.startswith('/status'):
                    send_message(chat_id, "Systems online, Sir.")
                else:
                    send_message(chat_id, f"I received your message: {text}. I am processing it, Sir.")
        time.sleep(1)

if __name__ == "__main__":
    main()

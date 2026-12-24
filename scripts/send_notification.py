import subprocess
import os

def send_notification(message):
    webhook_url = os.environ.get('DISCORD_WEBHOOK')
    if not webhook_url:
        print("Error: Webhook URL not found.")
        return

    # Using curl to send a JSON payload to the Discord Webhook
    payload = f'{{"content": "{message}"}}'
    subprocess.run(['curl', '-H', 'Content-Type: application/json', '-d', payload, webhook_url])

if __name__ == "__main__":
    send_notification("Systems online, Sir.")

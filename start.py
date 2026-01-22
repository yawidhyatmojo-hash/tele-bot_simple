from ai import detect_face
from tele import send_telegram_message
from datetime import datetime


allowed = ["thomas", "jhon", "simon"]
name, = detect_face()

time = datetime.now().strftime("%H:%M:%S")

if name not in allowed:
    send = f" this is not us"
else:
     send = f"god pls be with you {name}"

send_telegram_message(send, time)
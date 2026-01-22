import requests

TOKEN = "8326353475:AAGhBnEA4rjphb71HYZ_9AziJfPngyIFyLA"
CHAT_ID = 8576866530  




def send_telegram_message(send, time): 
     url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
     data = {   
         "chat_id": CHAT_ID,
         "text": send + " " + time, 
     }
     r = requests.post(url, data=data)
     print(r.text)


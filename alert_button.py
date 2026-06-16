  GNU nano 8.4                                         alert_button.py
import RPi.GPIO as GPIO
import requests
import threading

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

def send_message():
    r = requests.post(
        "https://api.telegram.org/bot8952450227:AAEG-oG5LUqmERIqkGxZFwN1O9wAJz0kfXo/sendMessage",
        json={"chat_id": "8950486832", "text": "Someone Pressed the button!!"},
    )
    print("Someone pressed the button")

def keyboard_listener():
    while True:
        input()  
        send_message()

threading.Thread(target=keyboard_listener, daemon=True).start()

while True:
    if GPIO.input(7) == GPIO.HIGH:
        send_message()

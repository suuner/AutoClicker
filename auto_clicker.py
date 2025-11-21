import time
import threading
from pynput.mouse import Controller, Button
from pynput.keyboard import Listener, KeyCode

TOGGLE_KEY_1 = KeyCode(char='-')
TOGGLE_KEY_2 = KeyCode(char='+')

clickiing1 = False
clicking2 = False

mouse = Controller()

def clicker():
    while True:
        if clickiing1:
            mouse.click(Button.left, 1)
            time.sleep(0.33) 

        elif clicking2:
            mouse.click(Button.left, 1)
            time.sleep(0.033)  

def toggle_event(key):
    global clickiing1, clicking2

    if key == TOGGLE_KEY_1:
        clickiing1 = not clickiing1
        clicking2 = False  # disable the other mode

    elif key == TOGGLE_KEY_2:
        clicking2 = not clicking2
        clickiing1 = False  # disable the other mode

click_thread = threading.Thread(target=clicker)
click_thread.daemon = True
click_thread.start()

with Listener(on_press=toggle_event) as listener:
    listener.join()

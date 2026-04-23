import pyautogui
import time

x = 0
time.sleep(5)
while x < 50:   
    pyautogui.click(x=1651, y=562)
    x += 1
    time.sleep(1)
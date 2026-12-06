import time
import platform
from datetime import datetime
import tkinter as tk

import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1.0

# Open Chrome and navigate to NDTV Business
pyautogui.hotkey("win", "r")
pyautogui.write("chrome https://www.ndtv.com/business", interval=0.05)
pyautogui.press("enter")

# Wait for the page to load, then copy the visible page text
time.sleep(5)
# 1. Move to the start of the text (x=200, y=350)
pyautogui.moveTo(1284, 855, duration=0.3)

# 2. Click and drag to the end of the text (x=500, y=350)
pyautogui.dragTo(2345, 855, duration=0.5, button='left')
pyautogui.hotkey("ctrl", "c")
time.sleep(0.2)

# Read the copied page text and keep it in one spreadsheet cell.

now = datetime.now()
date_text = now.strftime("%Y-%m-%d %H:%M:%S")
filename = f"daily_report_{now:%Y-%m-%d}.xlsx"


# Open Excel on Windows, then create a new workbook.

pyautogui.hotkey("win", "r")
pyautogui.write("excel", interval=0.1)
pyautogui.press("enter")
time.sleep(5)
pyautogui.press("space")

time.sleep(3)
pyautogui.write(date_text)
pyautogui.press("tab")
pyautogui.hotkey("ctrl", "v")
pyautogui.press("tab")
pyautogui.write("Market update captured for today's review.")
time.sleep(3)
# Save the report using today's date in its filename.
pyautogui.hotkey("ctrl", "s")

time.sleep(3)


pyautogui.write(filename, interval=0.05)
pyautogui.press("enter")
time.sleep(3)





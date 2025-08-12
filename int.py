import win32gui
import win32con
import win32api
import random
import time

# Get desktop device context
hdc = win32gui.GetDC(0)

try:
    while True:
        # Random rectangle coords
        left = random.randint(0, 1920)
        top = random.randint(0, 1080)
        right = left + random.randint(10, 200)
        bottom = top + random.randint(10, 200)

        # Random color (BGR)
        color = win32api.RGB(random.randint(0,255), random.randint(0,255), random.randint(0,255))

        # Fill rect with random color
        brush = win32gui.CreateSolidBrush(color)
        win32gui.FillRect(hdc, (left, top, right, bottom), brush)
        win32gui.DeleteObject(brush)

        time.sleep(0.01)
finally:
    win32gui.ReleaseDC(0, hdc)

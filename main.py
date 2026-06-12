import sounddevice as sd
import numpy as np
import pyautogui
import time

THRESHOLD = 4.0

clap_count = 0
first_clap_time = 0

def callback(indata, frames, time_info, status):
    global clap_count, first_clap_time

    volume = np.linalg.norm(indata)

    if volume > THRESHOLD:

        if clap_count == 0:
            clap_count = 1
            first_clap_time = time.time()
            print("Clap 1")

        elif clap_count == 1 and time.time() - first_clap_time < 1:
            print("Clap 2")
            print("✅ Double clap detected!")

            pyautogui.hotkey('alt', 'tab')

            clap_count = 0

    # Reset if second clap doesn't come within 1 second
    if clap_count == 1 and time.time() - first_clap_time > 1:
        clap_count = 0

print("Listening for double claps...")

with sd.InputStream(callback=callback):
    while True:
        sd.sleep(100)
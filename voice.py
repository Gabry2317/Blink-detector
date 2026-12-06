
import json
import pydirectinput
import platform
import sounddevice as sd
import numpy as np
import tkinter as tk
from pynput.keyboard import Controller, Key

# setup keyboard
sistema = platform.system()
pydirectinput.PAUSE = 0
kb = Controller()

# leggi json
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

KEY = config["KEY"]
NOICE = config["NOICE"]

DB = -100.0

# lettura microfono
def callback(indata, frames, time, status):
    global DB

    rms = np.sqrt(np.mean(indata ** 2))
    DB = 20 * np.log10(max(rms, 1e-10))

# finestra
root = tk.Tk()
root.title("Noise Monitor")
root.geometry("400x200")

label = tk.Label(root, text="", font=("Arial", 30))
label.pack(expand=True)

def update():
    label.config(text=f"{DB:.2f} dBFS")
    root.after(100, update)
    if (DB >= NOICE):
        if sistema == "Windows":
            pydirectinput.keyDown(KEY)
        elif sistema == "Linux":
            kb.press(KEY)
    else:
        if sistema == "Windows":
            pydirectinput.keyUp(KEY)
        elif sistema == "Linux":
            kb.release(KEY)

# avvio microfono
stream = sd.InputStream(
    channels=1,
    samplerate=44100,
    callback=callback,
    blocksize=4410
)

stream.start()

update()
root.mainloop()

stream.stop()
stream.close()

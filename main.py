import tkinter as tk
import psutil
import threading
import time
import GPUtil
import os
import assets
from assets import Log, log, config
import debug 

Log(data="$debug.clear-file")

gpus = GPUtil.getGPUs()
print("LOG: ", gpus)
Log(f"{gpus}")

# --------------------
# Safe stats container
# --------------------
stats = {
    "cpu": 0,
    "freq": 0,
    "ram": 0,
    "gpu": 0,
    "temp": 0
}

# --------------------
# CPU/RAM worker ONLY (no GPU yet)
# --------------------
def stats_worker():
    refreshrate=config(action="read", data="refresh-rate")
    if config(action="read", data="dev-mode") in [True, "True", "true"]:
        while True:
            stats["cpu"] = psutil.cpu_percent()
            f = psutil.cpu_freq()
            stats["freq"] = (f.current / 1000) if f and f.current else 0
            stats["ram"] = psutil.virtual_memory().percent
            stats["gpu"] = GPUtil.showUtilization()
            time.sleep(refreshrate)
    else:
        while True:
            stats["cpu"] = psutil.cpu_percent()
            f = psutil.cpu_freq()
            stats["freq"] = (f.current / 1000) if f and f.current else 0
            stats["ram"] = psutil.virtual_memory().percent
            time.sleep(refreshrate)

threading.Thread(target=stats_worker, daemon=True).start()

# --------------------
# UI
# --------------------
root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-alpha", config(action="read", data="opacity"))
root.geometry("260x140+100+100")

BG = "#111111"
FG = "#00FF00"

root.configure(bg=BG)

label = tk.Label(
    root,
    text="Loading...",
    font=("Consolas", 12, "bold"),
    fg=FG,
    bg=BG,
    justify="left",
    anchor="nw"
)
label.pack(fill="both", expand=True)

# --------------------
# Dragging (simple, safe)
# --------------------
drag = {"x": 0, "y": 0}

def start_drag(e):
    drag["x"] = e.x
    drag["y"] = e.y

def move(e):
    x = root.winfo_x() + (e.x - drag["x"])
    y = root.winfo_y() + (e.y - drag["y"])
    root.geometry(f"+{x}+{y}")

label.bind("<Button-1>", start_drag)
label.bind("<B1-Motion>", move)

# --------------------
# UI update loop (CRITICAL DO NOT CHANGE)
# --------------------
def update_ui():
    if config(action="read", data="dev-mode") in [True, "True", "true"]:
        text = (
            f"CPU: {stats['cpu']:5.1f}%\n"
            f"CPU: {stats['freq']:5.2f} GHz\n"
            f"CPU: {stats['temp']:5.1f}°C\n"
            f"GPU: {stats['gpu']:5.1f}%\n"
            f"RAM: {stats['ram']:5.1f}%"
        )
    elif config(action="read", data="dev-mode") in [False, "False", "false"]:
        text = (
            f"CPU: {stats['cpu']:5.1f}%\n"
            f"CPU: {stats['freq']:5.2f} GHz\n"
            f"RAM: {stats['ram']:5.1f}%"
        )
        root.geometry("140x80+100+100")
    else:
        log(f"Invalid dev-mode value: {config(action='read', data='dev-mode')} - defaulting to False")
        print(f"Invalid dev-mode value: {config(action='read', data='dev-mode')} - defaulting to False")
        text = (
            f"CPU: {stats['cpu']:5.1f}%\n"
            f"CPU: {stats['freq']:5.2f} GHz\n"
            f"RAM: {stats['ram']:5.1f}%"
        )
        root.geometry("140x89+100+100")

    label.config(text=text)

    root.after(200, update_ui)


while __name__ == '__main__':
    update_ui()
    root.mainloop()
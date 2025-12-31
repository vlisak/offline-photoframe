#!/usr/bin/env python3

import gc
import os
import random
import subprocess
import threading
import time
from datetime import datetime
from tkinter import (
    Button,
    Frame,
    Label,
    Radiobutton,
    Scale,
    StringVar,
    Tk,
)

from PIL import Image, ImageOps, ImageTk

# =========================
# KONFIGURACE
# =========================
IMAGE_DIR = "web_server_url_uploads_folder"
INTERVAL = 15  # 15 minut
REFRESH_INTERVAL = 600  # 10 minut

# =========================
# GLOBÁLNÍ STAV
# =========================
images = []
current_index = 0
play_mode = "random"
interval = INTERVAL
menu_visible = False
after_id = None
running = True
current_image_path = None

image_cache = {
    "prev": None,
    "current": None,
    "next": None,
}

# =========================
# EXIF DATUM
# =========================
EXIF_DATETIME_TAGS = (36867, 306)


def get_exif_datetime(img_path):
    try:
        img = Image.open(img_path)
        exif = img._getexif()
        if exif:
            for tag in EXIF_DATETIME_TAGS:
                if tag in exif:
                    return datetime.strptime(exif[tag], "%Y:%m:%d %H:%M:%S")
    except Exception:
        pass
    return datetime.fromtimestamp(os.path.getmtime(img_path))


def get_image_date(img_path):
    try:
        dt = get_exif_datetime(img_path)
        return dt.strftime("%d.%m.%Y %H:%M")
    except Exception:
        return "Datum nedostupné"


# =========================
# TKINTER
# =========================
root = Tk()
root.title("Slideshow")

root.attributes("-fullscreen", True)

root.update_idletasks()
root.update()


label = Label(root)
label.pack(fill="both", expand=True)

menu_frame = Frame(root, bg="lightgray")
menu_frame.place_forget()


# =========================
# NAČÍTÁNÍ OBRÁZKŮ
# =========================
def load_image_list():
    global images
    try:
        files = [
            os.path.join(IMAGE_DIR, f)
            for f in os.listdir(IMAGE_DIR)
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".webp"))
        ]
        images = sorted(files, key=get_exif_datetime)
        print(f"Načteno {len(images)} obrázků")
    except Exception as e:
        print("Chyba při načítání:", e)
        images = []


def refresh_images_periodically():
    while running:
        time.sleep(REFRESH_INTERVAL)
        if running:
            load_image_list()


# =========================
# VÝBĚR OBRÁZKŮ
# =========================
def get_random_image_path():
    if not images:
        load_image_list()
    return random.choice(images) if images else None


def get_image_by_index(idx):
    if not images:
        return None
    return images[idx % len(images)]


# =========================
# CACHE
# =========================
def clear_image_cache(key=None):
    if key:
        image_cache[key] = None
    else:
        for k in image_cache:
            image_cache[k] = None
    gc.collect()


def load_single_image(img_path, cache_key):
    if not img_path or not os.path.exists(img_path):
        return None
    try:
        img = Image.open(img_path)
        img = ImageOps.exif_transpose(img)
        w = root.winfo_width() or 800
        h = root.winfo_height() or 600
        iw, ih = img.size
        scale = min(w / iw, h / ih)
        img = img.resize(
            (int(iw * scale), int(ih * scale)),
            Image.Resampling.LANCZOS,
        )
        tk_img = ImageTk.PhotoImage(img)
        image_cache[cache_key] = tk_img
        return tk_img
    except Exception as e:
        print("Chyba obrázku:", e)
        return None


def preload_next_image():
    if play_mode == "random":
        next_path = get_random_image_path()
    else:
        next_path = get_image_by_index(current_index + 1)
    if next_path:
        load_single_image(next_path, "next")


# =========================
# SLIDESHOW
# =========================
def restart_timer():
    global after_id
    if after_id:
        root.after_cancel(after_id)
    after_id = root.after(int(interval * 1000 * 60), show_image)


def show_image():
    global after_id, current_image_path, current_index

    if menu_visible:
        restart_timer()
        return

    if play_mode == "random":
        current_image_path = get_random_image_path()
    else:
        current_image_path = get_image_by_index(current_index)

    if not current_image_path:
        restart_timer()
        return

    clear_image_cache("current")
    img = load_single_image(current_image_path, "current")
    if img:
        label.config(image=img)

    if play_mode == "sequential" and images:
        current_index = (current_index + 1) % len(images)

    threading.Thread(target=preload_next_image, daemon=True).start()
    restart_timer()


def init_slideshow():
    global current_index
    root.update_idletasks()
    root.update()
    load_image_list()
    if not images:
        return

    clear_image_cache()
    current_index = 0

    show_image()

    threading.Thread(target=refresh_images_periodically, daemon=True).start()

    root.update_idletasks()
    root.update()


# =========================
# MENU
# =========================
def toggle_menu(event=None):
    global menu_visible, after_id

    if menu_visible:
        menu_frame.place_forget()
        menu_visible = False
        restart_timer()
    else:
        if after_id:
            root.after_cancel(after_id)
        menu_frame.place(x=0, y=0, relwidth=1, relheight=1)
        menu_visible = True
        update_image_info()


def set_play_mode(mode):
    global play_mode, current_index, menu_visible

    play_mode = mode
    current_index = 0

    # menu je pořád otevřené, ale slideshow se musí překreslit
    menu_visible = False
    menu_frame.place_forget()

    init_slideshow()

    # menu zase zobrazíme
    menu_frame.place(x=0, y=0, relwidth=1, relheight=1)
    menu_visible = True


def set_interval(val):
    global interval
    interval = float(val)
    restart_timer()


def exit_app():
    global running
    running = False
    root.quit()
    root.destroy()


def shutdown_raspberry():
    global running
    running = False

    try:
        root.quit()
        root.destroy()
    except Exception:
        pass

    # krátká pauza, at se tinker stihne zavřít
    time.sleep(0.5)

    # Vypnutí systému
    subprocess.run(["sudo", "shutdown", "-h", "now"])


# =========================
# MENU UI
# =========================

# --- INFO O OBRÁZKU (ÚPLNĚ NAHOŘE) ---
image_info_label = Label(
    menu_frame,
    text="",
    font=("Arial", 30),
    bg="lightgray",
)
image_info_label.pack(side="top", pady=20)

# --- TITULEK ---
title = Label(
    menu_frame,
    text="Nastavení",
    font=("Arial", 28, "bold"),
    bg="lightgray",
)
title.pack(pady=20)

# --- HLAVNÍ OBSAH ---
content = Frame(menu_frame, bg="lightgray")
content.pack(expand=True)

mode_var = StringVar(value=play_mode)

rb_random = Radiobutton(
    content,
    text="Náhodné pořadí",
    variable=mode_var,
    value="random",
    command=lambda: set_play_mode("random"),
    font=("Arial", 20),
    bg="lightgray",
    activebackground="lightgray",
    padx=20,
    pady=20,
)

rb_random.pack(pady=10, fill="x")

rb_sequential = Radiobutton(
    content,
    text="Podle datumu",
    variable=mode_var,
    value="sequential",
    command=lambda: set_play_mode("sequential"),
    font=("Arial", 20),
    bg="lightgray",
    activebackground="lightgray",
    padx=20,
    pady=20,
)
rb_sequential.pack(pady=10, fill="x")


# Přepínání pozadí radiobuttonů když jsou zapnutý/vypnutý
def update_radio_styles(*_):
    if mode_var.get() == "random":
        rb_random.config(bg="#cceeff")
        rb_sequential.config(bg="lightgray")
    else:
        rb_random.config(bg="lightgray")
        rb_sequential.config(bg="#cceeff")


mode_var.trace_add("write", update_radio_styles)  # Napojení na změnu hodnoty
update_radio_styles()  # Inicializace

Label(
    content,
    text="Interval",
    font=("Arial", 20),
    bg="lightgray",
).pack(pady=10)

ui_scale = Scale(
    content,
    from_=1,
    to=60,
    orient="horizontal",
    command=set_interval,
    length=500,
    width=60,
    sliderlength=60,
    font=("Arial", 22, "bold"),
)

ui_scale.set(interval)
ui_scale.pack(pady=10)

Button(
    content,
    text="Zavřít menu",
    command=toggle_menu,
    font=("Arial", 20),
    width=20,
).pack(pady=20)

# --- UKONČIT (ÚPLNĚ DOLE NA OKRAJI) ---
bottom_frame = Frame(menu_frame, bg="lightgray")
bottom_frame.pack(side="bottom", fill="x", pady=20)

Button(
    bottom_frame,
    text="Ukončit program",
    command=exit_app,
    bg="#ff7f7f",
    fg="white",
    font=("Arial", 20),
    width=20,
).pack(side="left", padx=20)

Button(
    bottom_frame,
    text="Vypnout",
    command=shutdown_raspberry,
    bg="red",
    fg="white",
    font=("Arial", 20),
    width=20,
).pack(side="right", padx=20)


def update_image_info():
    if current_image_path:
        image_info_label.config(text=f"Vyfoceno {get_image_date(current_image_path)}")
    else:
        image_info_label.config(text="Žádný obrázek")


# =========================
# START
# =========================
label.bind("<Button-1>", toggle_menu)
root.bind("<Escape>", toggle_menu)

init_slideshow()
root.mainloop()

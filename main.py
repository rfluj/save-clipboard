import os
import time
import threading
import pyperclip
import datetime
import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox

# setting
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

SAVE_DIR = "saved_texts"
os.makedirs(SAVE_DIR, exist_ok=True)

is_running = False
last_clipboard = ""

# save methods
def get_today_filename():
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    return os.path.join(SAVE_DIR, f"words_{date_str}.txt")

def save_text_to_file(text):
    filename = get_today_filename()
    # check text already exists or not
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if text.strip() == line[:1]:
                    return False
    
    with open(filename, "a", encoding="utf-8") as f:
        f.write(text.strip() + "\n")
    update_file_list()

def clipboard_monitor():
    global is_running, last_clipboard
    while is_running:
        text = pyperclip.paste()
        if text and text != last_clipboard:
            last_clipboard = text
            save_text_to_file(text)
        time.sleep(0.5)

def start_monitoring():
    global is_running
    if not is_running:
        is_running = True
        status_label.configure(text="Active ✅", text_color="lightgreen")
        threading.Thread(target=clipboard_monitor, daemon=True).start()
    else:
        messagebox.showinfo("status", "Status already activate")

def stop_monitoring():
    global is_running
    is_running = False
    status_label.configure(text="Inactive ⛔", text_color="red")

# GUI
app = ctk.CTk()
app.title("Clipboard Saver")
app.geometry("580x450")
app.resizable(False, False)

frame = ctk.CTkFrame(app)
frame.pack(padx=20, pady=20, fill="both", expand=True)

title_label = ctk.CTkLabel(frame, text="📝 Clipboard Auto Saver", font=ctk.CTkFont(size=20, weight="bold"))
title_label.pack(pady=(10, 20))

# buttons
btn_frame = ctk.CTkFrame(frame)
btn_frame.pack(pady=10)

start_btn = ctk.CTkButton(btn_frame, text="Start", command=start_monitoring)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = ctk.CTkButton(btn_frame, text="Stop", fg_color="red", hover_color="#b33", command=stop_monitoring)
stop_btn.grid(row=0, column=1, padx=10)

status_label = ctk.CTkLabel(frame, text="Inactive ⛔", text_color="red", font=ctk.CTkFont(size=14))
status_label.pack(pady=(10, 20))

# files list
files_label = ctk.CTkLabel(frame, text="Saved files 📁:")
files_label.pack(anchor="w", padx=10)

file_listbox = tk.Listbox(frame, width=60, height=8, bg="#2b2b2b", fg="white", selectbackground="#3b3b3b", relief="flat")
file_listbox.pack(pady=(5, 10))

def update_file_list():
    file_listbox.delete(0, tk.END)
    files = sorted(os.listdir(SAVE_DIR), reverse=True)
    for f in files:
        file_listbox.insert(tk.END, f)

update_file_list()

# open file button
def open_selected_file():
    selected = file_listbox.curselection()
    if not selected:
        messagebox.showwarning("alert", "File didn't selected.")
        return
    filename = file_listbox.get(selected[0])
    filepath = os.path.join(SAVE_DIR, filename)
    os.startfile(filepath)
 
open_btn = ctk.CTkButton(frame, text="Open file 📂", command=open_selected_file)
open_btn.pack(pady=(5, 10))

app.mainloop()

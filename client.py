import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, simpledialog

# Socket create or connect krta hy
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 5555))

# Gets client name
root = tk.Tk()
root.withdraw()
myclient = simpledialog.askstring("Name", "Enter your name:", parent=root)
client.send(myclient.encode('utf-8'))

# Main Window
window = tk.Tk()
window.title(f"💬 Chatbot Client - {myclient}")
window.geometry("600x600")
window.configure(bg="#121212")

FONT = ("Segoe UI", 12)
BG_COLOR = "#121212"
TEXT_COLOR = "#FFFFFF"
MY_MSG_COLOR = "#2196F3"
OTHER_MSG_COLOR = "#4CAF50"
INPUT_BG = "#1E1E1E"

# Header
header = tk.Label(window, text=f"👋 Welcome, {myclient}", bg=BG_COLOR, fg="#BB86FC", font=("Segoe UI", 16, "bold"))
header.pack(pady=10)

# Chat Display krta hay
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=FONT, bg=INPUT_BG, fg=TEXT_COLOR)
chat_area.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
chat_area.config(state='disabled')

# Input Field
msg_entry = tk.Entry(window, font=FONT, bg=INPUT_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
msg_entry.pack(padx=10, pady=(0, 5), fill=tk.X)

# Chat tag colors
chat_area.tag_config('me', foreground=MY_MSG_COLOR)
chat_area.tag_config('other', foreground=OTHER_MSG_COLOR)

# Message bhejny ka functon
def send_message():
    message = msg_entry.get()
    msg_entry.delete(0, tk.END)
    if message:
        # Emoji k liye
        message = message.replace(":)", "😊").replace(":D", "😄").replace("<3", "❤️").replace(":p", "😛").replace(":/", "😕")
        full_message = f"{myclient}: {message}"
        client.send(full_message.encode('utf-8'))

# Displays messages
def display_message(msg):
    chat_area.config(state='normal')
    chat_area.insert(tk.END, "\n")

    tag = 'me' if msg.startswith(f"{myclient}:") else 'other'
    chat_area.insert(tk.END, msg + "\n", tag)

    chat_area.config(state='disabled')
    chat_area.yview(tk.END)

# Receives messages in thread
def receive_messages():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            display_message(msg)
        except:
            display_message("❌ Connection lost.")
            client.close()
            break

# Buttons
button_frame = tk.Frame(window, bg=BG_COLOR)
button_frame.pack(pady=5)

send_btn = tk.Button(button_frame, text="Send", font=FONT, bg="#3700B3", fg="white", command=send_message)
send_btn.pack(side=tk.LEFT, padx=5)

# Start thread
thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

# Run window
window.mainloop()

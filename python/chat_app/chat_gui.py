import tkinter as tk
from datetime import datetime

CHAT_FILE = "chat_history.txt"


def save_message(message):
    with open(CHAT_FILE, "a", encoding="utf-8") as file:
        file.write(message + "\n")


def load_chat_history():
    try:
        with open(CHAT_FILE, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("You"):
                    display_message(line.strip(), "right")
                else:
                    display_message(line.strip(), "left")
    except FileNotFoundError:
        pass


def display_message(message, side):
    bubble = tk.Label(
        chat_frame,
        text=message,
        bg="#DCF8C6" if side == "right" else "#FFFFFF",
        fg="black",
        padx=10,
        pady=5,
        wraplength=260,
        font=("Segoe UI", 10)
    )
    bubble.pack(anchor="e" if side == "right" else "w", pady=4, padx=10)

    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1.0)


def send_message(event=None):
    msg = message_entry.get().strip()
    if msg == "":
        return

    time = datetime.now().strftime("%H:%M")
    user_msg = f"You ({time}): {msg}"

    display_message(user_msg, "right")
    save_message(user_msg)
    message_entry.delete(0, tk.END)

    root.after(800, lambda: smart_reply(msg.lower()))


def smart_reply(user_msg):
    time = datetime.now().strftime("%H:%M")

    if "hi" in user_msg or "hello" in user_msg:
        reply = "Hello 😊"

    elif "how are you" in user_msg:
        reply = "I'm good! 😊"
        display_friend_message(reply, time)
        root.after(1200, lambda: display_friend_message("What about you?", datetime.now().strftime("%H:%M")))
        return

    elif "fine" in user_msg or "good" in user_msg:
        reply = "That's great to hear 😄"

    elif "bye" in user_msg:
        reply = "Bye 👋 Take care!"

    else:
        reply = "Hmm 🤔 tell me more."

    display_friend_message(reply, time)


def display_friend_message(reply, time):
    bot_msg = f"Friend ({time}): {reply}"
    display_message(bot_msg, "left")
    save_message(bot_msg)


# ---------------- UI SETUP ----------------

root = tk.Tk()
root.title("Chat Application")
root.geometry("420x550")
root.configure(bg="#ECE5DD")

header = tk.Label(
    root,
    text="Friend",
    bg="#075E54",
    fg="white",
    font=("Segoe UI", 14),
    pady=10
)
header.pack(fill="x")

chat_canvas = tk.Canvas(root, bg="#ECE5DD", highlightthickness=0)
chat_canvas.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(root, command=chat_canvas.yview)
scrollbar.pack(side="right", fill="y")

chat_canvas.configure(yscrollcommand=scrollbar.set)

chat_frame = tk.Frame(chat_canvas, bg="#ECE5DD")
chat_canvas.create_window((0, 0), window=chat_frame, anchor="nw")

chat_frame.bind(
    "<Configure>",
    lambda e: chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))
)

input_frame = tk.Frame(root, bg="#F0F0F0", pady=8)
input_frame.pack(fill="x")

message_entry = tk.Entry(input_frame, font=("Segoe UI", 11), width=30)
message_entry.pack(side="left", padx=10)
message_entry.bind("<Return>", send_message)

send_btn = tk.Button(
    input_frame,
    text="Send",
    bg="#128C7E",
    fg="white",
    font=("Segoe UI", 10),
    command=send_message
)
send_btn.pack(side="right", padx=10)

load_chat_history()

root.mainloop()

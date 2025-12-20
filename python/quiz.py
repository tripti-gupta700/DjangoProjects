import tkinter as tk
from tkinter import messagebox

# Quiz data
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["Python", "HTML", "C", "Java"],
        "answer": "HTML"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["5", "8", "10", "7"],
        "answer": "8"
    }
]

question_index = 0
score = 0
time_left = 10


def start_timer():
    global time_left
    timer_label.config(text=f"Time left: {time_left}s")

    if time_left > 0:
        time_left -= 1
        root.after(1000, start_timer)
    else:
        next_question()


def load_question():
    global time_left
    time_left = 10
    start_timer()

    question_label.config(text=questions[question_index]["question"])

    for i in range(4):
        options[i].config(text=questions[question_index]["options"][i])
        options[i].deselect()


def check_answer():
    global score
    selected = selected_option.get()

    if selected != "":
        if selected == questions[question_index]["answer"]:
            score += 1


def next_question():
    global question_index

    check_answer()
    question_index += 1

    if question_index < len(questions):
        load_question()
    else:
        messagebox.showinfo(
            "Quiz Completed",
            f"Your Score: {score}/{len(questions)}"
        )
        root.destroy()


# Tkinter window
root = tk.Tk()
root.title("Quiz Application")
root.geometry("400x300")

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=350)
question_label.pack(pady=20)

selected_option = tk.StringVar()

options = []
for option in range(4):
    rb = tk.Radiobutton(
        root,
        text="",
        variable=selected_option,
        value="",
        font=("Arial", 12),
        anchor="w",
        justify="left"
    )
    rb.pack(fill="x", padx=20)
    options.append(rb)

timer_label = tk.Label(root, text="Time left: 10s", fg="red", font=("Arial", 12))
timer_label.pack(pady=10)

next_btn = tk.Button(root, text="Next", command=next_question)
next_btn.pack(pady=10)


def set_radio_values():
    for i in range(4):
        options[i].config(
            value=questions[question_index]["options"][i]
        )


load_question()
set_radio_values()

root.mainloop()

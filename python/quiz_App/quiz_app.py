import tkinter as tk
from tkinter import messagebox
import sqlite3
import random
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime


# Database connection
conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM questions")
questions = cursor.fetchall()
random.shuffle(questions)

index = 0
score = 0
time_left = 10


def load_question():
    global time_left
    time_left = 10
    timer_label.config(text=f"Time Left: {time_left}s")

    q = questions[index]
    question_label.config(text=q[1])

    options = [q[2], q[3], q[4], q[5]]
    random.shuffle(options)

    for i in range(4):
        radio_buttons[i].config(text=options[i], value=options[i])
        radio_buttons[i].deselect()

    start_timer()


def start_timer():
    global time_left
    if time_left > 0:
        timer_label.config(text=f"Time Left: {time_left}s")
        time_left -= 1
        root.after(1000, start_timer)
    else:
        next_question()


def next_question():
    global index, score

    selected = selected_option.get()
    correct = questions[index][6]

    if selected == correct:
        score += 1

    index += 1

    if index < len(questions):
        load_question()
    else:
        show_result()


def show_result():
    percentage = (score / len(questions)) * 100

    if percentage >= 80:
        grade = "A"
        badge = "🥇 GOLD BADGE"
    elif percentage >= 60:
        grade = "B"
        badge = "🥈 SILVER BADGE"
    elif percentage >= 40:
        grade = "C"
        badge = "🥉 BRONZE BADGE"
    else:
        grade = "Fail"
        badge = "❌ NO BADGE"

    result_text = (
        f"Score: {score}/{len(questions)}\n"
        f"Percentage: {percentage:.2f}%\n"
        f"Grade: {grade}\n"
        f"Badge: {badge}"
    )

    messagebox.showinfo("Quiz Result", result_text)

    export_to_pdf(score, len(questions), percentage, grade)

    restart_btn.pack()



def restart_quiz():
    global index, score
    index = 0
    score = 0
    random.shuffle(questions)
    restart_btn.pack_forget()
    load_question()

def export_to_pdf(score, total, percentage, grade):
    file_name = f"Quiz_Result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width / 2, height - 100, "Quiz Result Report")

    c.setFont("Helvetica", 12)
    c.drawString(100, height - 160, f"Score: {score}/{total}")
    c.drawString(100, height - 190, f"Percentage: {percentage:.2f}%")
    c.drawString(100, height - 220, f"Grade: {grade}")

    c.drawString(100, height - 270, "Congratulations on completing the quiz!")

    c.save()



# GUI
root = tk.Tk()
root.title("Quiz Application")
root.geometry("450x350")

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=400)
question_label.pack(pady=20)

selected_option = tk.StringVar()

radio_buttons = []
for _ in range(4):
    rb = tk.Radiobutton(root, text="", variable=selected_option, font=("Arial", 12))
    rb.pack(anchor="w", padx=20)
    radio_buttons.append(rb)

timer_label = tk.Label(root, text="Time Left: 10s", fg="red")
timer_label.pack(pady=10)

next_btn = tk.Button(root, text="Next", command=next_question)
next_btn.pack()

restart_btn = tk.Button(root, text="Restart Quiz", command=restart_quiz)

load_question()
root.mainloop()

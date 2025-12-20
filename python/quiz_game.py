# Quiz Application

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python", "B. HTML", "C. C", "D. Java"],
        "answer": "B"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["A. 3", "B. 4", "C. 5", "D. 6"],
        "answer": "B"
    }
]

score = 0

print(" Welcome to the Quiz Application\n")

for i, q in enumerate(questions, start=1):
    print(f"Q{i}. {q['question']}")
    
    for option in q["options"]:
        print(option)
    
    user_answer = input("Enter your answer (A/B/C/D): ").upper()
    
    if user_answer == q["answer"]:
        print(" Correct!\n")
        score += 1
    else:
        print(" Wrong!\n")

print(" Quiz Completed!")
print(f"Your Score: {score}/{len(questions)}")

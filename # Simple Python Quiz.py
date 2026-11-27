# Simple Python Quiz

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Hyderabad"],
        "answer": "B"
    },
    {
        "question": "2. Which language is used for AI?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "3. What is 5 + 5?",
        "options": ["A. 8", "B. 9", "C. 10", "D. 15"],
        "answer": "C"
    },
    {
        "question": "4. Which one is an operating system?",
        "options": ["A. Python", "B. Windows", "C. Google", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "5. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    }
]

score = 0

print("===== ONLINE QUIZ =====")
print("Choose the correct option (A, B, C, or D)\n")

for q in questions:
    print(q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Your answer: ").upper()

    if user_answer == q["answer"]:
        print("Correct answer!\n")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"], "\n")

print("======================")
print("Quiz Completed!")
print("Your Score:", score, "/", len(questions))

if score == 5:
    print("Excellent! Perfect score!")
elif score >= 3:
    print("Good job!")
else:
    print("Keep practicing!")
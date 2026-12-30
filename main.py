import random


def load_questions(path):
    questions = []

    with open(path, "r") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            if "|" not in line:
                print(f"Warning: Invalid line {line_number}")
                continue

            parts = line.split("|", 1)

            if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
                print(f"Warning: Invalid line {line_number}")
                continue

            question = parts[0].strip()
            answer = parts[1].strip()

            questions.append({
                "question": question,
                "answer": answer
            })

    return questions


def ask_question(q):
    print("\n" + q["question"])
    user_answer = input("Your answer: ")

    correct_answer = q["answer"]

    if user_answer.strip().lower() == correct_answer.strip().lower():
        print("Correct!")
        return True

    else:
        print("Wrong!")
        return False


def play_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions found!")
        return

    random.shuffle(questions)

    print("\nWelcome to QuizCraft!")
    print("Total available questions:", len(questions))

    while True:
        try:
            count = int(input("\nHow many questions do you want to answer? "))

            if 1 <= count <= len(questions):
                break

            print("Please enter a valid number.")

        except ValueError:
            print("Please enter a number.")

    selected_questions = questions[:count]

    score = 0
    wrong_answers = []

    for q in selected_questions:
        if ask_question(q):
            score += 1
        else:
            wrong_answers.append(q)

    percentage = (score / count) * 100

    print("\n========== QUIZ RESULT ==========")
    print("Total Questions:", count)
    print("Correct Answers:", score)
    print("Wrong Answers:", len(wrong_answers))
    print("Percentage:", round(percentage, 2), "%")

    if wrong_answers:
        print("\nReview Your Wrong Answers:")

        for q in wrong_answers:
            print("Question:", q["question"])
            print("Correct Answer:", q["answer"])

    print("=================================")


while True:
    play_quiz()

    again = input("\nPlay again? (y/n): ").strip().lower()

    if again != "y":
        print("\nThank you for playing QuizCraft!")
        break

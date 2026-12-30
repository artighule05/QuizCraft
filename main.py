def load_questions(filename):
    questions = []

    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) == 6:
                questions.append(parts)

    return questions


def run_quiz():
    questions = load_questions("questions.txt")
    score = 0

    print("\n===== QUIZCRAFT =====")
    print("Welcome to Python Quiz Game!\n")

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}. {q[0]}")

        for j in range(1, 5):
            print(f"{j}. {q[j]}")

        answer = input("Enter your answer (1-4): ")

        if answer == q[5]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct option:", q[5])

    print("\n===== QUIZ RESULT =====")
    print("Total Questions:", len(questions))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(questions) - score)
    print("Final Score:", score, "/", len(questions))


run_quiz()

from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, answer):
        if self.choices:
            answer = answer.strip().upper()
            options = ["A", "B", "C", "D"]

            if answer not in options[:len(self.choices)]:
                return False

            selected = self.choices[options.index(answer)]
            return selected.strip().lower() == self.answer.strip().lower()

        return answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions_data):
        self.name = name
        self.questions = [
            Question(item["text"], item["answer"], item.get("choices"))
            for item in questions_data
        ]


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def play(self):
        score = 0
        total = len(self.deck.questions)

        print("\nDeck:", self.deck.name)
        print("-" * 30)

        for number, question in enumerate(self.deck.questions, 1):
            print(f"\nQ{number}. {question.text}")

            if question.choices:
                for index, option in enumerate(question.choices):
                    print(f"{chr(65 + index)}) {option}")
                answer = input("Enter option (A/B/C/D): ")
            else:
                answer = input("Your answer: ")

            if question.check(answer):
                print("Correct answer!")
                score += 1
            else:
                print("Wrong answer!")
                print("Correct answer:", question.answer)

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat()
        }

        print("\nQuiz Completed!")
        print(f"Your Score: {score}/{total}")
        return result

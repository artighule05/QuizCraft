from models import Deck, QuizSession
from storage import load_decks, save_result, show_stats


def main():
    print("=" * 40)
    print("WELCOME TO QUIZCRAFT")
    print("=" * 40)

    name = input("\nEnter your name: ").strip()
    if not name:
        name = "Player"

    data = load_decks()
    decks = {
        deck_name: Deck(deck_name, questions)
        for deck_name, questions in data.items()
    }

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose Deck and Play Quiz")
        print("2. View My Stats")
        print("3. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            deck_names = list(decks.keys())
            print("\nAvailable Decks:")

            for index, deck_name in enumerate(deck_names, 1):
                print(f"{index}. {deck_name}")

            print("0. Back to Main Menu")
            selected = input("\nChoose a deck: ").strip()

            if selected == "0":
                continue

            if selected.isdigit() and 1 <= int(selected) <= len(deck_names):
                deck = decks[deck_names[int(selected) - 1]]
                result = QuizSession(deck).play()
                save_result(name, result)
                print("\nYour progress has been saved!")
            else:
                print("Invalid deck choice!")

        elif choice == "2":
            show_stats(name)

        elif choice == "3":
            print("\nThank you for playing QuizCraft!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

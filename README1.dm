QuizCraft – Flashcard & Quiz Trainer
QuizCraft is a beginner-friendly Python quiz application. It organises questions into decks, supports multiple-choice and typed answers, and saves each player's quiz history in a JSON file.
Features
Separate quiz decks for Python and DBMS
Question, Deck, and QuizSession classes
Multiple-choice questions with A, B, C, and D options
Typed-answer questions
Player-specific progress saved in progress.json
Statistics showing attempts and best score for each deck
Creates progress.json automatically if it is missing
Project Files
main.py – application menu and program flow
models.py – Question, Deck, and QuizSession classes
storage.py – JSON loading, saving, and statistics
decks.json – quiz decks and questions
progress.json – saved player results
Requirements
Python 3.8 or later
No external Python packages required
How to Run
Download or clone this repository.
Open the project folder in VS Code or a terminal.
Run:
python main.py
On Windows, you can also use:
py main.py
Enter a player name.
Choose a deck, answer the questions, and view your stats from the main menu.
Progress Data
Quiz results are stored locally in progress.json. Each player's results are kept under their name and separated by deck.

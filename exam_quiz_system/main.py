"""Entry point for the Exam/Quiz Preparation System."""

import random

OPTION_LETTERS = "ABCD"

QUESTIONS = [
    {
        "text": "Which keyword defines a function in Python?",
        "options": ["func", "def", "function", "lambda"],
        "answer": "B",
    },
    {
        "text": "Which data type stores key-value pairs?",
        "options": ["list", "tuple", "dict", "set"],
        "answer": "C",
    },
    {
        "text": "What does the Single Responsibility Principle say?",
        "options": [
            "A class should have one reason to change",
            "A class should have one method",
            "A program should have one class",
            "A function should have one line",
        ],
        "answer": "A",
    },
    {
        "text": "Which Git command records staged changes?",
        "options": ["git add", "git push", "git status", "git commit"],
        "answer": "D",
    },
    {
        "text": "What is refactoring?",
        "options": [
            "Adding new features",
            "Rewriting a program from scratch",
            "Improving code structure without changing behaviour",
            "Fixing syntax errors",
        ],
        "answer": "C",
    },
]


def is_correct(question: dict, answer: str) -> bool:
    """Return True if the answer letter matches the correct option."""
    return answer.strip().upper() == question["answer"]


def calculate_percentage(score: int, total: int) -> float:
    """Return the score as a percentage, or 0.0 for an empty quiz."""
    if total == 0:
        return 0.0
    return score / total * 100


def shuffle_questions(questions: list) -> list:
    """Return the questions in random order, leaving the original as is."""
    return random.sample(questions, len(questions))


def read_choice(prompt: str, valid_choices: str) -> str:
    """Ask repeatedly until the user enters one of the valid characters."""
    while True:
        choice = input(prompt).strip().upper()
        if len(choice) == 1 and choice in valid_choices:
            return choice
        print(f"Please enter one of: {', '.join(valid_choices)}")


def ask_question(number: int, question: dict) -> bool:
    """Display one question, read the answer and report the result."""
    print(f"\nQ{number}. {question['text']}")
    for letter, option in zip(OPTION_LETTERS, question["options"]):
        print(f"   {letter}) {option}")

    answer = read_choice("Your answer: ", OPTION_LETTERS)
    if is_correct(question, answer):
        print("Correct!")
        return True
    print(f"Incorrect. The correct answer is {question['answer']}.")
    return False


def take_quiz(questions: list) -> int:
    """Run a quiz over all questions in random order and return the score."""
    score = 0
    for number, question in enumerate(shuffle_questions(questions), start=1):
        if ask_question(number, question):
            score += 1

    percentage = calculate_percentage(score, len(questions))
    print(f"\nYou scored {score}/{len(questions)} ({percentage:.0f}%)")
    return score


def main() -> None:
    """Show the main menu until the user exits."""
    while True:
        print("\n=== Exam/Quiz Preparation System ===")
        print("1. Take Quiz")
        print("0. Exit")
        if read_choice("Choose an option: ", "10") == "0":
            print("Goodbye!")
            return
        take_quiz(QUESTIONS)


if __name__ == "__main__":
    main()

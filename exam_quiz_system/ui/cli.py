"""Reads from and writes to the terminal."""

from typing import List

from models.question import Question


def show(message: str = "") -> None:
    """Print a message."""
    print(message)


def read_choice(prompt: str, valid_choices: List[str]) -> str:
    """Ask repeatedly until the user enters one of the valid choices."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        show(f"Please enter one of: {', '.join(valid_choices)}")


def read_text(prompt: str) -> str:
    """Ask repeatedly until the user enters some text."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        show("This cannot be empty.")


def read_optional(prompt: str) -> str:
    """Read text that may be left empty."""
    return input(prompt).strip()


def confirm(prompt: str) -> bool:
    """Ask a yes/no question."""
    return read_choice(f"{prompt} (y/n): ", ["y", "n"]) == "y"


def choose(title: str, options: List[str]) -> int:
    """Show a numbered list and return the index of the chosen item."""
    show(title)
    for number, option in enumerate(options, start=1):
        show(f"{number}. {option}")
    return read_number("Choose a number: ", 1, len(options)) - 1


def read_number(prompt: str, minimum: int, maximum: int) -> int:
    """Ask repeatedly until the user enters a number within the range."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            number = None
        if number is not None and minimum <= number <= maximum:
            return number
        show(f"Please enter a number from {minimum} to {maximum}.")


def read_answer(question: Question) -> str:
    """Ask repeatedly until the question accepts the answer's form."""
    while True:
        answer = input(f"Your answer ({question.answer_format}): ")
        if question.accepts(answer):
            return answer
        show(f"Please enter {question.answer_format}.")


def show_question(number: int, question: Question) -> None:
    """Display a question and any answer choices."""
    show(f"\nQ{number}. [{question.topic}] {question.text}")
    for choice in question.choices:
        show(f"   {choice}")


def show_result(question: Question, is_correct: bool) -> None:
    """Tell the student whether the answer was right, and why."""
    if is_correct:
        show("Correct!")
    else:
        show(f"Incorrect. The correct answer is: {question.correct_answer}")
    if question.explanation:
        show(f"Why: {question.explanation}")

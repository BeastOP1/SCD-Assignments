
import string
from typing import Any, Dict, List

from models.question import DIFFICULTIES, Question
from services import csv_importer
from services.question_service import QuestionService
from ui import cli
from ui.menu import run_menu


def _read_mcq() -> Dict[str, Any]:
    count = cli.read_number("How many options (2-6)? ", 2, 6)
    letters = string.ascii_uppercase[:count]
    options = [cli.read_text(f"Option {letter}: ") for letter in letters]
    valid = list(letters) + list(letters.lower())
    answer = cli.read_choice("Correct option letter: ", valid).upper()
    return {"options": options, "correct_index": letters.index(answer)}


def _read_true_false() -> Dict[str, Any]:
    return {"is_true": cli.confirm("Is the statement true?")}


def _read_short_answer() -> Dict[str, Any]:
    answers = cli.read_text("Accepted answers, separated by |: ")
    return {"accepted_answers": _split(answers, "|")}


def _split(text: str, separator: str) -> List[str]:
    return [part.strip() for part in text.split(separator) if part.strip()]


ANSWER_READERS = {
    "mcq": ("Multiple choice", _read_mcq),
    "true_false": ("True/False", _read_true_false),
    "short_answer": ("Short answer", _read_short_answer),
}


class QuestionMenu:
    """Lets the user add, import, find, edit and delete questions."""

    def __init__(self, question_service: QuestionService):
        self._service = question_service

    def run(self) -> None:
        """Show the question bank menu until the user goes back."""
        run_menu("Question Bank", [
            ("List or search questions", self._search),
            ("Add question", self._add),
            ("Import questions from CSV", self._import),
            ("Edit question", self._edit),
            ("Delete question", self._delete),
        ])

    def _search(self) -> None:
        keyword = cli.read_optional("Keyword (Enter for all): ")
        questions = self._service.search(keyword)
        for question in questions:
            cli.show(f"{question.question_id}  [{question.subject} > "
                     f"{question.topic}] {question.text}")
        cli.show(f"{len(questions)} question(s) found.")

    def _add(self) -> None:
        type_names = list(ANSWER_READERS)
        chosen = cli.choose("Question type:",
                            [ANSWER_READERS[name][0] for name in type_names])
        type_name = type_names[chosen]
        data = {
            "type": type_name,
            "text": cli.read_text("Question: "),
            "subject": cli.read_text("Subject: "),
            "topic": cli.read_text("Topic: "),
            "difficulty": DIFFICULTIES[
                cli.choose("Difficulty:", list(DIFFICULTIES))],
            **ANSWER_READERS[type_name][1](),
            "explanation": cli.read_optional("Explanation (optional): "),
            "tags": _split(
                cli.read_optional("Tags, separated by commas (optional): "),
                ","),
        }
        question = self._service.add(data)
        cli.show(f"Saved as {question.question_id}.")

    def _import(self) -> None:
        # "Copy as path" in Windows puts quotes around the path.
        path = cli.read_text("Path of the CSV file: ").strip('"')
        records, bad_rows = csv_importer.read_questions(path)
        added, rejected = self._service.add_many(records)
        cli.show(f"{added} question(s) imported.")
        for problem in bad_rows + rejected:
            cli.show(f"Skipped - {problem}")

    def _edit(self) -> None:
        question = self._ask_for_question()
        cli.show("Press Enter to keep the current value.")
        changes: Dict[str, Any] = {}
        for field in ("text", "subject", "topic", "difficulty",
                      "explanation"):
            current = getattr(question, field)
            value = cli.read_optional(f"{field.capitalize()} [{current}]: ")
            if value:
                changes[field] = (value.lower() if field == "difficulty"
                                  else value)
        tags = cli.read_optional(f"Tags [{', '.join(question.tags)}]: ")
        if tags:
            changes["tags"] = _split(tags, ",")
        if cli.confirm("Change the answer?"):
            changes.update(ANSWER_READERS[question.type_name][1]())
        self._service.update(question.question_id, changes)
        cli.show("Question updated.")

    def _delete(self) -> None:
        question = self._ask_for_question()
        if cli.confirm("Delete this question?"):
            self._service.delete(question.question_id)
            cli.show("Question deleted.")

    def _ask_for_question(self) -> Question:
        question = self._service.get(cli.read_text("Question ID: "))
        cli.show(question.text)
        for choice in question.choices:
            cli.show(f"   {choice}")
        cli.show(f"Answer: {question.correct_answer}")
        return question

"""Question types that know how to check their own answers."""

import string
from abc import ABC, abstractmethod
from typing import List


class Question(ABC):
    """Contract shared by every question type.

    Args:
        question_id: Unique identifier of the question.
        text: The question shown to the student.
        topic: Name of the topic the question belongs to.
        difficulty: "easy", "medium" or "hard".
        explanation: Optional note explaining the correct answer.
    """

    def __init__(self, question_id: str, text: str, topic: str,
                 difficulty: str = "medium", explanation: str = ""):
        self._question_id = question_id
        self._text = text
        self._topic = topic
        self._difficulty = difficulty
        self._explanation = explanation

    @property
    def question_id(self) -> str:
        """Unique identifier of the question."""
        return self._question_id

    @property
    def text(self) -> str:
        """The question shown to the student."""
        return self._text

    @property
    def topic(self) -> str:
        """Name of the topic the question belongs to."""
        return self._topic

    @property
    def difficulty(self) -> str:
        """Difficulty level of the question."""
        return self._difficulty

    @property
    def explanation(self) -> str:
        """Note explaining the correct answer, or an empty string."""
        return self._explanation

    @property
    def choices(self) -> List[str]:
        """Answer choices to display; empty if there are none."""
        return []

    @property
    @abstractmethod
    def correct_answer(self) -> str:
        """The correct answer in a form the student can read."""

    @property
    @abstractmethod
    def answer_format(self) -> str:
        """Short description of what a valid answer looks like."""

    @abstractmethod
    def accepts(self, answer: str) -> bool:
        """Return True if the answer is in a form that can be graded."""

    @abstractmethod
    def check_answer(self, answer: str) -> bool:
        """Return True if the answer is correct."""


class MCQQuestion(Question):
    """Multiple-choice question answered with an option letter."""

    def __init__(self, question_id: str, text: str, topic: str,
                 options: List[str], correct_index: int, **details):
        super().__init__(question_id, text, topic, **details)
        self._options = list(options)
        self._correct_index = correct_index

    @property
    def _letters(self) -> str:
        return string.ascii_uppercase[:len(self._options)]

    @property
    def choices(self) -> List[str]:
        return [f"{letter}) {option}"
                for letter, option in zip(self._letters, self._options)]

    @property
    def correct_answer(self) -> str:
        return self.choices[self._correct_index]

    @property
    def answer_format(self) -> str:
        return ", ".join(self._letters)

    def accepts(self, answer: str) -> bool:
        return answer.strip().upper() in list(self._letters)

    def check_answer(self, answer: str) -> bool:
        return answer.strip().upper() == self._letters[self._correct_index]


class TrueFalseQuestion(Question):
    """Statement the student marks as true or false."""

    _TRUE_ANSWERS = ("t", "true")
    _FALSE_ANSWERS = ("f", "false")

    def __init__(self, question_id: str, text: str, topic: str,
                 is_true: bool, **details):
        super().__init__(question_id, text, topic, **details)
        self._is_true = is_true

    @property
    def correct_answer(self) -> str:
        return "True" if self._is_true else "False"

    @property
    def answer_format(self) -> str:
        return "T, F"

    def accepts(self, answer: str) -> bool:
        return (answer.strip().lower()
                in self._TRUE_ANSWERS + self._FALSE_ANSWERS)

    def check_answer(self, answer: str) -> bool:
        expected = (self._TRUE_ANSWERS if self._is_true
                    else self._FALSE_ANSWERS)
        return answer.strip().lower() in expected


class ShortAnswerQuestion(Question):
    """Question answered in words; several answers may be accepted."""

    def __init__(self, question_id: str, text: str, topic: str,
                 accepted_answers: List[str], **details):
        super().__init__(question_id, text, topic, **details)
        self._accepted_answers = list(accepted_answers)

    @staticmethod
    def _normalize(answer: str) -> str:
        """Ignore letter case and extra spaces."""
        return " ".join(answer.split()).casefold()

    @property
    def correct_answer(self) -> str:
        return " / ".join(self._accepted_answers)

    @property
    def answer_format(self) -> str:
        return "a short answer"

    def accepts(self, answer: str) -> bool:
        return bool(answer.strip())

    def check_answer(self, answer: str) -> bool:
        return self._normalize(answer) in [
            self._normalize(accepted) for accepted in self._accepted_answers]

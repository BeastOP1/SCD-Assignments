

import string
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from exceptions.custom_exceptions import InvalidQuestionError

DIFFICULTIES = ("easy", "medium", "hard")


def _require_text(value: Any, name: str) -> str:
    """Return the trimmed text, or raise an error if it is blank."""
    if not isinstance(value, str) or not value.strip():
        raise InvalidQuestionError(f"The {name} cannot be empty.")
    return value.strip()


def _require_text_list(values: Any, name: str) -> List[str]:
    """Return a list of trimmed texts, or raise an error."""
    if not isinstance(values, (list, tuple)):
        raise InvalidQuestionError(f"The {name}s must be a list.")
    return [_require_text(value, name) for value in values]


class Question(ABC):
    """Contract shared by every question type.

    Args:
        question_id: Unique identifier of the question.
        text: The question shown to the student.
        topic: Name of the topic the question belongs to.
        subject: Name of the subject the topic belongs to.
        difficulty: "easy", "medium" or "hard".
        explanation: Optional note explaining the correct answer.
        tags: Optional keywords.

    Raises:
        InvalidQuestionError: If any value is not valid.
    """

    type_name = ""

    def __init__(self, question_id: str, text: str, topic: str,
                 subject: str = "General", difficulty: str = "medium",
                 explanation: str = "", tags: Optional[List[str]] = None):
        self._question_id = _require_text(question_id, "question ID")
        self._text = _require_text(text, "question text")
        self._topic = _require_text(topic, "topic")
        self._subject = _require_text(subject, "subject")
        if difficulty not in DIFFICULTIES:
            raise InvalidQuestionError(
                f"Difficulty must be one of: {', '.join(DIFFICULTIES)}.")
        self._difficulty = difficulty
        if not isinstance(explanation, str):
            raise InvalidQuestionError("The explanation must be text.")
        self._explanation = explanation.strip()
        self._tags = _require_text_list(tags or [], "tag")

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
    def subject(self) -> str:
        """Name of the subject the topic belongs to."""
        return self._subject

    @property
    def tags(self) -> List[str]:
        """Copy of the keywords."""
        return list(self._tags)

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

    def to_dict(self) -> Dict[str, Any]:
        """Return the question as plain data, including its type."""
        return {
            "id": self._question_id,
            "type": self.type_name,
            "text": self._text,
            "subject": self._subject,
            "topic": self._topic,
            "difficulty": self._difficulty,
            "tags": self.tags,
            "explanation": self._explanation,
            **self._answer_data(),
        }

    @abstractmethod
    def _answer_data(self) -> Dict[str, Any]:
        """Return the fields that only this question type has."""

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

    type_name = "mcq"

    def __init__(self, question_id: str, text: str, topic: str,
                 options: List[str], correct_index: int, **details):
        super().__init__(question_id, text, topic, **details)
        self._options = _require_text_list(options, "option")
        if not 2 <= len(self._options) <= len(string.ascii_uppercase):
            raise InvalidQuestionError("An MCQ needs 2 to 26 options.")
        if type(correct_index) is not int or not (
                0 <= correct_index < len(self._options)):
            raise InvalidQuestionError(
                "The correct answer must be one of the options.")
        self._correct_index = correct_index

    def _answer_data(self) -> Dict[str, Any]:
        return {"options": list(self._options),
                "correct_index": self._correct_index}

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

    type_name = "true_false"
    _TRUE_ANSWERS = ("t", "true")
    _FALSE_ANSWERS = ("f", "false")

    def __init__(self, question_id: str, text: str, topic: str,
                 is_true: bool, **details):
        super().__init__(question_id, text, topic, **details)
        if not isinstance(is_true, bool):
            raise InvalidQuestionError("The answer must be true or false.")
        self._is_true = is_true

    def _answer_data(self) -> Dict[str, Any]:
        return {"is_true": self._is_true}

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

    type_name = "short_answer"

    def __init__(self, question_id: str, text: str, topic: str,
                 accepted_answers: List[str], **details):
        super().__init__(question_id, text, topic, **details)
        self._accepted_answers = _require_text_list(
            accepted_answers, "accepted answer")
        if not self._accepted_answers:
            raise InvalidQuestionError("Add at least one accepted answer.")

    def _answer_data(self) -> Dict[str, Any]:
        return {"accepted_answers": list(self._accepted_answers)}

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
